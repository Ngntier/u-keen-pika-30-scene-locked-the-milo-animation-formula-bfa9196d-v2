import os

FORMULA = """MILO SCENE-LOCK
TEMPLATE/shot: [CHAR][STYLE][action+camera][SOUND]; no morph/extra limbs/text/flicker.
CHAR verbatim, never paraphrase: 'Milo, round orange tabby, cream muzzle/belly, 3 forehead stripes, big amber eyes, nicked left ear, teal scarf, stubby legs, 2.5-head build, 2D storybook, ink outline.'
STYLE: indigo/teal rain, amber lantern key, soft rim, wet reflections, grain, 16:9.
PIPELINE: Midjourney v6 --cref milo-sheet.png --cw 80 --ar 16:9 key frames > Runway Gen-4 i2v, 5s/shot, seed 417, motion 3 > Topaz 2x upscale, 24fps; reject drift (stripes/scarf/eyes), regen same seed.
SOUND/shot: rain bed -18dB, lantern hum 220Hz+chime on glow, felt-piano C-E-G, no dialogue, mews beats 2/6, same mix/reverb.
BEATS: 1 rainy street, Milo enters, lantern dark. 2 puddle reflection, mew, hum in. 3 alley run, tracking. 4 lantern found, glow rises. 5 gust, shields flame. 6 lit lantern, hum/piano resolve, push-in. Only action/camera/glow change; CHAR/STYLE/SOUND byte-identical."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
