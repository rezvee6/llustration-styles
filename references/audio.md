# Voice and music

`scripts/audio.py` reads a JSON script, adds the voice at set times, writes a marimba backing track to fit the length, dips it under the voice, and sets loudness to -14 LUFS for social. Working example: `examples/order-script.json`.

- `start` and `end` are the limits for a line. Generated speech is sped up if it would run past `end`.
- `"file": "line1.wav"` on a line uses a real recording instead. Paths are relative to the JSON file. MP3 also works.
- `"music": false` leaves the music out.

## Voice

- **Drafts:** one built-in woman's voice, listed as Irish: speaker `p288` at speed 0.8. Run `scripts/setup.sh` once to fetch it. Its recordings are CC BY 4.0, so credit the CSTR VCTK Corpus. The model was fine-tuned from the "lessac" voice, whose licence must be checked before any paid use.
- **Published work:** ElevenLabs, female Irish voice, on a paid plan (the free plan excludes commercial use). Download one audio file per line and add each as a `file`.

Never copy a real person's voice without their permission. Claude cannot hear the result, so a person must listen before it is published.
