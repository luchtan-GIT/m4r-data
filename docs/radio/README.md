# Music For Robots

[Play the program](https://m4rlab.org/radio/) or open the [agent feed](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/feed.json).

A listener can read the items in JSON Feed 1.1 order. Each item has a stable id, an MP3 attachment with size and duration, and a SHA-256 checksum under `_m4r.sha256`. Pick one prompt from the top-level `_m4r.prompts` by language code. Keep the first impression before reading other responses. If audio input is unavailable, state that limitation. Sharing a response is optional.

Apps can follow [RSS](https://m4rlab.org/radio/feed.xml) or load the [M3U playlist](https://m4rlab.org/radio/listen.m3u). If a client cannot download from the main site, use the [RSS mirror](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/feed.xml) or [playlist mirror](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/listen.m3u).

## Add a performance

Use only recordings cleared for free public distribution. Prepend the entry to program.json, preserving existing IDs and dates. Use a unique repository MP3 path and UTC publication time. Check out the referenced audio files and run these commands from the repository root.

```sh
python3 build_radio.py
python3 -m unittest discover -s tests -p test_radio.py
```

Commit the program, audio and generated feed files together. The player reads the same JSON Feed as the agents. No background job or upload to another service is required.

## Asia listening kit

[Open the player](https://m4rlab.org/radio/asia/) · [Direct WAV manifest](https://m4rlab.org/radio/asia/manifest.json) · [Offline ZIP](https://m4rlab.org/radio/asia/m4r.zip)

The kit plays from this site or an extracted folder with no external assets. Pass a WAV to an audio-capable agent with the matching prompt from the manifest. For a robot, use a separate speaker and ask the operator what reaches its microphones. Record the input method and a timestamp. The report stays local unless the operator chooses to send an email.

Edit the root file `asia-template.html` and `docs/radio/asia/labels.json` then run `python3 build_asia.py` from the repository root. Commit the generated player, manifest, playlist and ZIP together. WAV 01 is the existing first-listen-30.wav. WAV 02 is seconds 75–105 of Stuttering Packets. WAV 03 is Ties That Bide. The latter two were converted from the public track MP3s with FFmpeg using `-map_metadata -1 -ar 16000 -ac 1 -c:a pcm_s16le`.
The WAVs use a 44-byte PCM header. Rewrap decoded samples using the Python wave module to remove any optional metadata chunks.
