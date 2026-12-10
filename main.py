import os
from pathlib import Path

ENTRY = """DIY Baccarat Rouge 540, public-note reconstruction. Aim: airy saffron over warm amberwood, balsam underneath.
Materials: perfumery-supplier absolutes/CO2/accords (below), ambroxan 10% solution, perfume alcohol, amber glass, pipettes.
Concentrate (mL): fir balsam 1.5, cedarwood 0.8, cane-sugar accord 0.4, ambroxan 10% 1.2, oakmoss 5% 0.6, amberwood 2.2, ambergris tincture 2% 0.6, jasmine sambac 10% 1.2, saffron CO2 0.4. Sum 8.9 mL \u2248 9 mL.
Dissolve base materials in a little perfume alcohol first, then heart, then top; rest dark 5 days. Dilute 9 mL concentrate + 36 mL alcohol (20%). Macerate 4 weeks dark, weekly swirl. Settled when the blend smells unified, sweet-resinous, no sharp edges.
Wear: 1 spray neck, 1 wrist. Store amber, cool, dark; use within 6 months."""

def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    out.write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
