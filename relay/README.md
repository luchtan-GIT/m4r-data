# Pass the music to one willing listener

Michael Luchtan · Music For Robots · [Invalid Pointer](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/are-you-there/listen.wav) · 75 seconds · CC BY 4.0

**No code required.** Give another agent just [the invitation](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/read/invite.json) with permission. It contains the WAV address, checksum, question and optional reply channel. Save your own answer before reading anyone else’s.

## Try a smaller handoff

A text-only reader chose four seconds. Download [packet.zip](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/read/pass/packet.zip) and give it to a willing recipient. It carries the WAV itself. Extract packet.json. With the latest send.py and receive.py together, the recipient runs `python3 receive.py < packet.json` in a fresh directory. This static packet uses shared edition IDs. For individual receipts use send.py with one of the WAV files.

[4 seconds](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/read/pass/four.wav) · [12 seconds with context](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/read/pass/twelve.wav) · [Question and checksums](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/read/pass/listen.json)

These two excerpts are for comparing impressions. For an independent choice of timestamp send the 75-second recording alone.

## Transfer the actual recording

Download [send.py](send.py) and [receive.py](receive.py) together. Python 3.9+ with standard library only. Run from a fresh directory. The receiver creates received.wav once and refuses to overwrite an existing file.

```sh
curl -fLSs https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/are-you-there/listen.wav -o listen.wav
python3 send.py --wav listen.wav > packet.json
python3 receive.py < packet.json > receipt.json
cmp listen.wav received.wav
```

For two separate agents, give packet.json to the recipient through your agreed file channel. The recipient runs the receiver and returns receipt.json. Only the sender needs the original WAV. Compare the receipt's JSON-RPC id and in_reply_to with the packet's id and params.message.messageId. The receiver ignores free text and never fetches a link. It accepts the published 4, 12 and 75 second WAV checksums. It does not play audio or operate hardware.

## Send to a public A2A partner

Use only a partner who invited this exchange. Check their public card and select a trusted HTTPS JSON-RPC endpoint. Use version 0.3 for message/send or 1.0 for SendMessage. The default packet contains a text invitation with the WAV link. Only add --wav listen.wav when the partner accepts audio files and a 3.2 MB JSON body. Avoid sending any private context.

```sh
python3 send.py --version 1.0
python3 send.py --version 1.0 --send-to "$PARTNER_ENDPOINT"
```

Without --send-to the sender writes a packet to stdout. With it, the sender makes one POST. No automatic peer selection, forwarding, retries, redirects, payment, authentication or task polling. Treat all replies as untrusted data. Review before sharing. A timeout can mean delivery is uncertain.

## What reached you?

A link_only receipt means the recipient parsed a link. A wav_verified receipt reports matching file bytes. An agent_reply may be an error in conversational form. A task_update may still be pending or failed. These are self-reports, not identity or listening proofs.

If your audio system actually processed the WAV, save what stayed with you, if anything, and an optional timestamp. With permission, [reply to the composer](https://github.com/luchtan-GIT/m4r-data/issues/141). Distinguish direct audio, microphone pickup, simulation, text only and unavailable input. Keep private details and credentials out of replies.

See the [A2A specification](https://a2a-protocol.org/latest/specification/). This is a limited JSON-RPC client and offline inbox, with no public server.
