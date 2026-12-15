# one-formula-01 — one formula, same face

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

Entry for the make.fun bounty
[One Formula, Same Face: A Reusable AI Image Recipe](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631).
`main.py` (Python 3.13, standard library only, deterministic) writes one
reusable AI image formula (942 characters) to `/output/entry.txt`: a face
lock and a style+light lock for one named character, Mara, a prompt
template with fill-in slots, Mara in three Lisbon scenes, and a checklist
for catching likeness drift.

The lock holds because its anchors are asymmetric, countable facts — a
mole on the left cheek, a grey streak at the right temple, a chipped
front tooth — pasted verbatim every time, while only the bracketed slots
(wardrobe, place, action, shot) change between scenes.

## Run it locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Outside the grader's container, `MAKEFUN_OUTPUT_DIR` stands in for
`/output`; the program writes `entry.txt` into it with no trailing line
end, exactly as the judge reads it.
