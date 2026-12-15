"""Copy speaker notes from speaker-notes.md into the PPTX notes pane, without touching the slides.
Run with a Python that has python-pptx:  <venv>/bin/python sync_notes.py"""
import re
import sys
from pathlib import Path

from pptx import Presentation

HERE = Path(__file__).parent
PPTX = HERE / "SummerNest-final-presentation.pptx"
MD = HERE / "speaker-notes.md"


def parse(md_text):
    """Return {slide_number: (speaker, text)} from '## Slide N: title [Speaker]' sections."""
    out = {}
    parts = re.split(r"^## Slide (\d+):.*?\[(\w+)\]\s*$", md_text, flags=re.M)
    for i in range(1, len(parts), 3):
        num, speaker, body = int(parts[i]), parts[i + 1], parts[i + 2]
        body = body.split("\n---", 1)[0]
        lines = [ln for ln in body.strip().splitlines() if not re.match(r"^\*.*words?.*\*$", ln.strip(), re.I)]
        out[num] = (speaker, "\n".join(lines).strip())
    return out


notes = parse(MD.read_text(encoding="utf-8"))
prs = Presentation(PPTX)
if set(notes) != set(range(1, len(prs.slides) + 1)):
    sys.exit(f"Slide numbers in the md {sorted(notes)} don't match {len(prs.slides)} slides; nothing changed.")
for i, slide in enumerate(prs.slides, 1):
    speaker, text = notes[i]
    slide.notes_slide.notes_text_frame.text = f"[{speaker}]\n\n{text}"
prs.save(PPTX)
total = sum(len(t.split()) for _, t in notes.values())
print(f"Synced notes for {len(notes)} slides, {total} words.")
