import os

TEXT = (
    "Blue Hour, Built Backwards — 20g, 15% spray. On a 0.1g scale, weigh "
    "into an amber bottle, taring between additions: sandalwood 0.8g, "
    "cedarwood 0.7g, incense 0.2g. Add 8g perfumer's alcohol, cap, rest "
    "7 days in the dark so the woods marry before the bright notes "
    "arrive. Then grapefruit 0.7g, lemon 0.4g, mint 0.1g, ginger 0.1g "
    "and 9g more alcohol (3g concentrate + 17g alcohol; 190-proof grain "
    "alcohol works). Mint and ginger stay tiny on purpose — a cool "
    "edge, never toothpaste. Shake 30 seconds, macerate 14 days shaking "
    "daily week one, rest 48 hours, decant off sediment. Smoky woods "
    "below, citrus-cool sparkle above: Bleu's arc, built in reverse. "
    "Patch-test one spray inside your elbow and wait 24 hours; keep "
    "sprayed skin out of sun and stop if it itches or reddens."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
