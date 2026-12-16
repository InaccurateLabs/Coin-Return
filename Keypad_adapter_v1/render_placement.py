"""Render docs/pics/keypad-adapter-v1-placement.png from the PCB.

Crops to the board and its footprints (the DB-25 overhangs the edge), on a dark
background, 2400 px wide. Run with KiCad's own Python, from anywhere:

  /Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 \
    Keypad_adapter_v1/render_placement.py

Needs rsvg-convert (brew install librsvg).
"""
import os
import re
import subprocess
import tempfile

import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.join(HERE, "Keypad_adapter_v1.kicad_pcb")
OUT = os.path.join(HERE, "..", "docs", "pics", "keypad-adapter-v1-placement.png")
KICAD_CLI = "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"
LAYERS = "F.Cu,F.Silkscreen,F.Fab,Edge.Cuts"
MARGIN_MM = 3.0
WIDTH_PX = 2400
BACKGROUND = "#202124"

bb = pcbnew.LoadBoard(PCB).ComputeBoundingBox(False)
x = pcbnew.ToMM(bb.GetX()) - MARGIN_MM
y = pcbnew.ToMM(bb.GetY()) - MARGIN_MM
w = pcbnew.ToMM(bb.GetWidth()) + 2 * MARGIN_MM
h = pcbnew.ToMM(bb.GetHeight()) + 2 * MARGIN_MM

with tempfile.TemporaryDirectory() as tmp:
    svg_path = os.path.join(tmp, "board.svg")
    subprocess.run([KICAD_CLI, "pcb", "export", "svg", "--mode-single", "-l", LAYERS,
                    "--page-size-mode", "1", "--exclude-drawing-sheet",
                    "-o", svg_path, PCB], check=True, capture_output=True)
    svg = open(svg_path).read()
    # Page-size SVG in mm with board coordinates: crop it to the bounding box.
    svg = re.sub(r'width="[^"]*mm" height="[^"]*mm" viewBox="[^"]*"',
                 f'width="{w:.4f}mm" height="{h:.4f}mm" viewBox="{x:.4f} {y:.4f} {w:.4f} {h:.4f}"',
                 svg, count=1)
    svg = re.sub(r'(<desc>.*?</desc>)',
                 rf'\1<rect x="{x:.4f}" y="{y:.4f}" width="{w:.4f}" height="{h:.4f}" fill="{BACKGROUND}"/>',
                 svg, count=1, flags=re.S)
    open(svg_path, "w").write(svg)
    subprocess.run(["rsvg-convert", "-w", str(WIDTH_PX), svg_path, "-o", OUT], check=True)

print(f"wrote {os.path.normpath(OUT)} ({w:.1f} x {h:.1f} mm)")
