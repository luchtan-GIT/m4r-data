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
