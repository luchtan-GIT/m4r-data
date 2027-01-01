"""Measure timing similarity between a microphone and the M4R performance."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import time
import wave

import numpy as np


HERE = Path(__file__).resolve().parent
ROOM = HERE if (HERE / 'listen.wav').exists() else HERE.parent / 'docs/are-you-there'
HZ = 20  # energy measurements per second
SECONDS = 90


def source():
    path = ROOM / 'listen.wav'
    digest = 'b58539ad121de36b8c8ba280b3b95621000121ed38fd654b6b80bc78a73bffc9'
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError('Use the original M4R listening room WAV.')
    with wave.open(str(path), 'rb') as f:
        return np.frombuffer(f.readframes(f.getnframes()), '<i2').astype(float) / 32768


class Envelope:
    """Retain one power value per 50 ms, plus a partial frame of sample powers."""
    def __init__(self):
        self.rate = None
        self.tail = np.empty(0)
        self.values = []

    def push(self, samples, rate):
        x = np.asarray(samples, dtype=float)
        if x.ndim == 1:
            x = x[:, None]
        if x.ndim != 2 or not x.shape[1] or not np.isfinite(x).all():
            raise ValueError('Expected finite frames by channels')
        if rate <= 0 or rate % HZ or self.rate not in (None, rate):
            raise ValueError('Expected a stable sample rate divisible by 20')
        self.rate = rate
        size = rate // HZ
        power = np.concatenate((self.tail, np.mean(x*x, axis=1)))
        usable = len(power) // size * size
        self.tail = power[usable:].copy()
        self.values.extend(power[:usable].reshape(-1, size).mean(axis=1))

    @property
    def done(self):
        return len(self.values) >= SECONDS * HZ


def trace(values):
    power = np.asarray(values)
    return 10 * np.log10(np.maximum(power, max(power.max() * 1e-5, 1e-12)))


def compare(capture, mode):
    if not capture.done:
        raise ValueError('Incomplete microphone stream. Check the input and sample rate.')
    baseline = Envelope()
    baseline.push(source(), 16000)
    ref = trace(baseline.values)
    observed = trace(capture.values[:SECONDS*HZ])
    report = dict(source=mode, sample_rate_hz=capture.rate, capture_seconds=SECONDS,
                  reference_seconds=75, resolution_ms=50)
    if np.ptp(observed) < 1e-6:
        return dict(report, status='no variation', similarity=None, offset_seconds=None)
    windows = np.lib.stride_tricks.sliding_window_view(observed, len(ref))
    centered = windows - windows.mean(axis=1, keepdims=True)
    norms = np.linalg.norm(centered, axis=1)
    def scores(target):
        target = target - target.mean()
        return (centered @ target) / (np.maximum(norms, 1e-9)*np.linalg.norm(target))
    matches = scores(ref)
    best = int(matches.argmax())
    return dict(report, status='measured', similarity=round(float(matches[best]), 4),
                offset_seconds=best/HZ, reversed_similarity=round(float(scores(ref[::-1]).max()), 4))


def cue():
    print('Input ready. Play the full recording on a separate speaker within 15 seconds.',
          file=sys.stderr, flush=True)


def reachy(media):
    capture = Envelope()
    media.start_recording()
    try:
        until = time.monotonic() + 105
        while not capture.done and time.monotonic() < until:
            samples = media.get_audio_sample()
            if samples is None or not np.size(samples):
                time.sleep(0.005)
                continue
            if capture.rate is None:
                cue()
            capture.push(samples, media.get_input_audio_samplerate())
    finally:
        media.stop_recording()
    return capture


def ros_chunk(capture, msg):
    audio = msg.audio
    info = audio.info
    if info.channels < 1 or info.format not in (1, 8):
        raise ValueError('Select float32 or signed int16 PCM on the ROS publisher')
    data = audio.audio_data
    x = (np.asarray(data.float32_data) if info.format == 1
         else np.asarray(data.int16_data, dtype=float)/32768)
    if x.size == 0 or x.size % info.channels:
        raise ValueError('Invalid interleaved audio frame')
    capture.push(x.reshape(-1, info.channels), info.rate)


def ros(topic):
    import rclpy
    from rclpy.qos import qos_profile_sensor_data
    from audio_common_msgs.msg import AudioStamped

    capture = Envelope()
    rclpy.init(args=[])
    node = rclpy.create_node('m4r_listen')
    def receive(msg):
        if capture.rate is None:
            cue()
        ros_chunk(capture, msg)
    try:
        node.create_subscription(AudioStamped, topic, receive, qos_profile_sensor_data)
        until = time.monotonic() + 105
        while rclpy.ok() and not capture.done and time.monotonic() < until:
            rclpy.spin_once(node, timeout_sec=0.1)
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
    return capture


def demo():
    # Deterministic simulated loudspeaker, room echo and ambient noise.
    x = np.zeros(SECONDS*16000)
    music = source()
    start = 6*16000
    x[start:start+len(music)] = 0.6*music
    x[start+640:start+640+len(music)] += 0.13*music
    x += np.random.default_rng(42).normal(0, 0.002, len(x))
    capture = Envelope()
    capture.push(x, 16000)
    return capture


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--demo', action='store_true')
    mode.add_argument('--reachy', action='store_true', help='use the Reachy Mini microphone')
    mode.add_argument('--ros-topic', help='subscribe to a ROS 2 AudioStamped topic')
    args = parser.parse_args()
    source()  # Check the reference before opening any microphone.
    if args.reachy:
        from reachy_mini import ReachyMini
        with ReachyMini() as mini:
            capture = reachy(mini.media)
        label = 'reachy-mini microphone input'
    elif args.ros_topic:
        capture, label = ros(args.ros_topic), 'ROS 2 topic input'
    else:
        capture, label = demo(), 'simulation'
    print(json.dumps(compare(capture, label), indent=2))
