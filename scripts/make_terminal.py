#!/usr/bin/env python3
"""Writes assets/terminal.svg: a hand-made SMIL typing animation (no JavaScript, works inside a GitHub README). Edit LINES and re-run."""
import os
from xml.sax.saxutils import escape

# (command, [output lines as (text, colour)])
C_OUT, C_HI, C_DIM = "#c9d1d9", "#d2a8ff", "#8b949e"
LINES = [
    ("whoami", [("tarilka0gg: co-founder and founding engineer at BreezyOps", C_OUT)]),
    ("echo $DISTRO", [("Simple Linux (Gentoo underneath, its own installer)", C_OUT)]),
    ("cat ~/.stack", [("C  C++  CUDA  ROCm  ASM  Rust  Zig  Python", C_HI)]),
    ("ls ~/projects", [("simple-linux  gentoo-installer  ustan  portage-store  underterm  ytcli  Ring-2Zero", C_OUT)]),
]
W, CW, FS, LH, TOP, PAD = 760, 9.6, 16, 24, 62, 28
PROMPT = [("tarilka0gg@gentoo", "#3fb950"), (" ~ ", "#58a6ff"), ("$ ", "#8b949e")]
PW = sum(len(t) for t, _ in PROMPT) * CW
FONT = 'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"'
rows = sum(1 + len(o) for _, o in LINES) + 1
H = int(TOP + rows * LH + 22)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal: {escape(", ".join(c for c, _ in LINES))}">',
     '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1117"/><stop offset="1" stop-color="#0d1117"/></linearGradient>',
     '<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1f6feb"/><stop offset="1" stop-color="#58a6ff"/></linearGradient></defs>',
     f'<rect width="{W}" height="{H}" rx="14" fill="url(#bg)" stroke="#30363d"/><rect width="{W}" height="4" rx="2" fill="url(#bar)"/>',
     '<circle cx="26" cy="26" r="6" fill="#ff7b72"/><circle cx="46" cy="26" r="6" fill="#d29922"/><circle cx="66" cy="26" r="6" fill="#3fb950"/>',
     f'<text x="{W/2}" y="31" fill="#8b949e" {FONT} font-size="13" text-anchor="middle">tarilka0gg@gentoo: ~</text>']

def prompt(y, t):
    x = PAD
    for text, col in PROMPT:
        o.append(f'<text x="{x:.1f}" y="{y}" {FONT} font-size="{FS}" fill="{col}" xml:space="preserve" opacity="0"><set attributeName="opacity" to="1" begin="{t:.2f}s" fill="freeze"/>{text}</text>')
        x += len(text) * CW

t, y = 0.6, TOP + 18
for i, (cmd, outs) in enumerate(LINES):
    prompt(y, t)
    w = len(cmd) * CW
    o.append(f'<clipPath id="c{i}"><rect x="{PAD+PW:.1f}" y="{y-18}" width="0" height="26"><animate attributeName="width" from="0" to="{w:.1f}" begin="{t:.2f}s" dur="{len(cmd)*0.07:.2f}s" fill="freeze"/></rect></clipPath>')
    o.append(f'<text x="{PAD+PW:.1f}" y="{y}" {FONT} font-size="{FS}" fill="#e6edf3" clip-path="url(#c{i})">{escape(cmd)}</text>')
    t += len(cmd) * 0.07 + 0.35
    y += LH
    for j, (text, col) in enumerate(outs):
        w = len(text) * CW
        d = max(0.5, len(text) * 0.022)
        o.append(f'<clipPath id="r{i}_{j}"><rect x="{PAD}" y="{y-18}" width="0" height="26"><animate attributeName="width" from="0" to="{w:.1f}" begin="{t:.2f}s" dur="{d:.2f}s" fill="freeze"/></rect></clipPath>')
        o.append(f'<text x="{PAD}" y="{y}" {FONT} font-size="{FS}" fill="{col}" xml:space="preserve" clip-path="url(#r{i}_{j})">{escape(text)}</text>')
        t += d + 0.3
        y += LH
prompt(y, t)
o.append(f'<rect x="{PAD+PW:.1f}" y="{y-14}" width="9" height="18" fill="#e6edf3" opacity="0"><animate attributeName="opacity" values="1;0;1" dur="1.1s" begin="{t:.2f}s" repeatCount="indefinite"/></rect>')
o.append("</svg>")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "terminal.svg"), "w").write("\n".join(o))
