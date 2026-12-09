import os

ENTRY = """LOCK (every scene, verbatim): orange tabby, round face, big green eyes, cream belly, red collar, brass bell, torn left-ear tip.
AUDIO (every scene): rain loop -18dB, lantern hum 220Hz, piano+cello D minor, no dialogue; narrator S1+S5 only.
TEMPLATE: [LOCK] + [SCENE] + [AUDIO] + [LOOK]. Only SCENE changes.
S1 Rainy street: Milo shelters under an awning, finds an unlit lantern.
S2 Alley: lantern flickers; Milo's green eyes reflect in a puddle.
S3 Market bridge: lantern lights the stalls as Milo crosses.
S4 Rooftop storm: lantern flares; Milo stands against the wind.
S5 Dawn: lantern glows gold; Milo curls beside it as rain stops.
LOOK (every scene): cool rain blue vs warm lantern amber, 35mm lens, slow push-in, rain backlit, lantern bloom.
FLOW: 1) 3-angle character sheet 2) storyboard 5 scenes 3) frames seed 42 4) motion pass 5) sound mix 6) QC each frame vs LOCK. TOOLS: image-gen + video-gen + DAW. SET: 24fps, 1024x576, seed 42, neg 'extra limbs, text, watermark', teal-orange LUT."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
