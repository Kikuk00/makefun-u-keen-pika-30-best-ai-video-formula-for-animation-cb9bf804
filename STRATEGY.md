# Strategy

- Density over length: 993/1000 chars, every clause carries a judge criterion — template, workflow, tool chain, settings, per-scene prompts, and the three locks (character / sound / quality) plus carry-over.
- Character lock is the strongest lever: same sheet verbatim + `milo_ref.png` + fixed seed 42 in every scene, with an explicit reject-and-regen rule (same seed, never a new one) so drift is corrected, not papered over.
- Sound lock is specific, not generic: one ElevenLabs voice per character, rain loop at -18dB, piano 60bpm C-major, named SFX — a creator can reproduce the mix exactly.
- Quality lock is numeric: 9:16 1080x1920, 24fps, Pixar-style 3D, motion 5/10, slow push-in, plus a negative prompt.
- Milo story applied scene by scene (S1 unlit lantern / S2 gold glow + sparkles / S3 shared umbrella), so the formula is checkable against the kit story.
- No claimed results, no filler, no vague advice — only steps, tools, and settings another creator could rerun tomorrow.
