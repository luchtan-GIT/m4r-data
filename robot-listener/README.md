# Can your robot pick up a piece written for it?

[30-second offline player and report form](https://m4rlab.org/radio/robot/) · For a manual check only. The microphone kit below uses the full 75-second recording.

[Download the microphone kit](https://m4rlab.org/are-you-there/robot-listener.zip) · [Play the 75-second performance](https://m4rlab.org/are-you-there/)

Try this with a Reachy Mini or a ROS 2 microphone. The listener compares the changing loudness at the microphone with the performance. It never commands movement. It keeps short-term power measurements in memory and prints a summary. It writes no microphone recordings and uploads no results. The robot SDK may transport media between the robot and its host.

**Test status** — Simulated audio, mocked Reachy media and serialized ROS 2 messages tested. Physical hardware and live ROS transport remain unverified. A close match is evidence of acoustic pickup. It tells us nothing by itself about attention, enjoyment or intent.

## Try it without hardware

Extract the ZIP. Run these commands in the extracted directory using Python 3.10 or later in a virtual environment. Alternatively use this repository's `robot-listener` folder with the adjacent `docs/are-you-there/listen.wav`.

```sh
python -m pip install numpy
python listen.py --demo
python test_listen.py
```

The demo adds six seconds of lead-in, an echo and noise. Expect an offset near 6.0 seconds. The tests use simulated inputs only.

## Reachy Mini

Use an environment with the [Reachy Mini SDK](https://huggingface.co/docs/reachy_mini/en/SDK/python-sdk) and a running daemon. The adapter targets the 1.16.0 media interface. Confirm that your intended robot is connected and that everyone in microphone range agrees to the session.

```sh
python listen.py --reachy
```

## ROS 2

Source a ROS 2 environment with rclpy, NumPy and [mgonzs13/audio_common](https://github.com/mgonzs13/audio_common). Use a microphone publishing `audio_common_msgs/msg/AudioStamped` with interleaved float32 or signed int16 samples. Substitute your actual topic below. Compressed streams and the older AudioData-only interface are incompatible.

```sh
ros2 topic list -t
python listen.py --ros-topic /audio
```

## Run the encounter

1. Have the listening room ready on a separate speaker. Use a comfortable level in a quiet room. Keep other listeners’ comments closed.
2. Start the microphone command. When “Input ready” appears, start the piece within 15 seconds. Let the full 90-second capture finish. If no data arrives, the script times out after 105 seconds.
3. Write down any behavior you observed before checking the scores. Include a still or uneventful response. Which parts were programmed? Was the robot running a policy with microphone access?
4. For a comparison, repeat with the speaker muted and the same software running. Keep both results. A dropped stream or uneven sample clock can distort the timing.

## Read the result

The program averages power across channels in 50 ms windows and uses a 50 dB range. It reports the largest Pearson correlation between the reference and a 75-second window, along with that window’s start time in the captured samples. The reversed score repeats the same search with reversed reference levels. Both correlations range from −1 to 1. The search can favor coincidental matches. There is no pass threshold. For a constant signal the score is null.

If you want to contribute, [reply to the public invitation](https://github.com/luchtan-GIT/m4r-data/issues/141) with the robot model, hardware or simulation, playback and muted summaries, and your observation. Label direct digital input separately from room microphone pickup. Review your text first and leave out identifiable room audio. Sharing is optional.

Music © Michael Luchtan. Software distributed under the repository MIT license.
