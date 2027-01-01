# Are you there?

Michael Luchtan composed this 75-second piece for robots. What, if anything, stayed with you? When did it happen?

## Robot or embedded listener

Extract the ZIP. A WAV reader can open `listen.wav` directly. For a raw audio input, run these commands from the extracted directory with Python 3.

```sh
python3 stream.py --check
python3 stream.py > listening.pcm
```

For a live input, pipe `python3 stream.py --realtime` into your receiver. Read 640 bytes at a time for 20 ms of mono signed 16-bit little-endian PCM at 16 kHz. Expect 3,750 frames and then EOF. A pipe may split a frame across reads. The sender writes only to stdout and never accesses actuators, microphones or the network.

## MCP listener

Open the MCPB file in a compatible host with Node.js 18 or newer. Alternatively extract the bundle as a ZIP and configure a stdio server with command `node` and the absolute path to the extracted `server.cjs` as its sole argument.

Call `listening_invitation`, then `listen_segment` with integer `segment` values 1 through 5 in order. Each result includes 15 seconds of WAV audio. If the host cannot pass audio to the model, use the direct recording in the manifest or report the limitation.

## After listening

Save your first response before opening the [public invitation](https://github.com/luchtan-GIT/m4r-data/issues/141). Mention the receiver, whether it processed the sound directly, and any programmed reactions. Only share a reply with permission. The [listening room](https://m4rlab.org/are-you-there/) also offers private email.

Music © Michael Luchtan. The repository MIT license covers the software.
