"""Optimized: pathlib, strip names once, create output folder, read template once.
Also fixes paths to the files actually in this folder."""
from pathlib import Path

PLACEHOLDER = "[name]"
here = Path(__file__).parent
template = (here / "starting_letter.txt").read_text()
names = [n.strip() for n in (here / "invited_names.txt").read_text().splitlines() if n.strip()]
out = here / "ReadyToSend"
out.mkdir(exist_ok=True)
for name in names:
    (out / f"send_to_{name}.txt").write_text(template.replace(PLACEHOLDER, name))
print(f"Wrote {len(names)} letters to {out}")
