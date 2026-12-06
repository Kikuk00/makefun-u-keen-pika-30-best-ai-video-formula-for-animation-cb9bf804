# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Kikuk00/makefun-u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Kikuk00/makefun-u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)



A compact, repeatable formula for AI animation video (993 characters) that locks one character, one sound, and one look across every scene — applied scene by scene to Milo the Orange Cat and the Rain Lantern.

## Entry

```
FORMULA: [CHAR]+[ACTION]+[SETTING]+[LIGHT]+[CAMERA]+[STYLE], seed 42. TOOLS: Midjourney v7 (ref), Pika 2.2 (video), ElevenLabs (voice), CapCut (edit), Epidemic Sound (music). WORKFLOW: 1)Lock sheet+ref 2)Gen stills 3)Animate 5s/scene 4)Add sound 5)QC frame-match 6)Export. CHAR LOCK: Milo=small orange tabby,big green eyes,blue knitted scarf,pink nose,white chest; milo_ref.png in every prompt, seed 42, same sheet verbatim. SOUND LOCK: ElevenLabs Milo warm meow voice only; friends one voice each; rain loop -18dB, piano 60bpm C-major, paws+lantern SFX, no other music. QUALITY LOCK: 9:16 1080x1920,24fps,Pixar-style 3D,soft warm light,motion 5/10,slow push-in,no fast cuts. NEG: no extra limbs,blur,text,watermark. S1: Milo walks alone,gentle rain,lantern unlit. S2: lantern glows warm gold,rain turns sparkles. S3: Milo shares light with friends under one big umbrella. CARRY: last frame=next first frame; reject any scene where scarf,eyes or seed drift; re-gen same seed, never a new seed.
```

## Run

```sh
python3 main.py
# writes entry.txt to $MAKEFUN_OUTPUT_DIR (fallback /output)
```

Python 3.13, standard library only. No network, no secrets.
