#!/usr/bin/env python3
"""Writes assets/stats.svg: repositories, stars and followers of a user, forks and private ones counted too, and a language bar
for those that are not forks.
Public repositories are read live. Private ones need a token that can see them, which the Action does not have, so run
`GITHUB_TOKEN=$(gh auth token) update_stats.py --private` locally: it stores only counts and language byte totals (no names)
in assets/private.json, which the daily run then merges in.   usage: update_stats.py [user] | update_stats.py --private [user]"""
import json, os, sys, urllib.request

ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
USER = ARGS[0] if ARGS else "tarilka0gg"
HERE = os.path.dirname(os.path.abspath(__file__))
PRIVATE = os.path.join(HERE, "..", "assets", "private.json")
COLORS = {"Rust": "#dea584", "Shell": "#89e051", "Python": "#3572A5", "Zig": "#ec915c", "JavaScript": "#f1e05a", "CSS": "#663399",
          "HTML": "#e34c26", "Go": "#00ADD8", "C": "#555555", "C++": "#f34b7d", "Cuda": "#76b900", "Assembly": "#6E4C13", "Cython": "#fedf5b", "Nix": "#7e7eff", "Makefile": "#427819"}

def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-stats"})
    if os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def pages(path):
    out, n = [], 1
    while True:
        part = api(f"{path}&per_page=100&page={n}")
        out += part
        if len(part) < 100:
            return out
        n += 1

def langs_of(repos):
    out = {}
    for r in repos:
        for name, n in api(f"/repos/{r['full_name']}/languages").items():
            out[name] = out.get(name, 0) + n
    return out

if "--private" in sys.argv:
    allp = [r for r in pages("/user/repos?affiliation=owner") if r["private"] and r["owner"]["login"] == USER]
    mine = [r for r in allp if not r["fork"]]
    json.dump({"repos": len(mine), "forks": len(allp) - len(mine), "stars": sum(r["stargazers_count"] for r in allp), "languages": langs_of(mine)}, open(PRIVATE, "w"), indent=1, sort_keys=True)
    print(f"{len(mine)} private repos, {len(allp) - len(mine)} private forks")
    sys.exit(0)

user = api(f"/users/{USER}")
priv = json.load(open(PRIVATE)) if os.path.exists(PRIVATE) else {"repos": 0, "languages": {}}
priv_forks = priv.get("forks", 0)
allpub = pages(f"/users/{USER}/repos?type=owner")
repos = [r for r in allpub if not r["fork"]]
forks = len(allpub) - len(repos) + priv_forks
langs = langs_of(repos)
for name, n in priv["languages"].items():
    langs[name] = langs.get(name, 0) + n
total = sum(langs.values()) or 1
top = sorted(langs.items(), key=lambda kv: -kv[1])
shown, rest = top[:6], sum(n for _, n in top[6:])
if rest:
    shown.append(("Other", rest))
stars = sum(r["stargazers_count"] for r in allpub) + priv.get("stars", 0)
private = priv["repos"] + priv_forks
everything = len(allpub) + private

W, H, PAD = 760, 230, 28
font = 'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="GitHub statistics of {USER}">',
     '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d1117"/><stop offset="1" stop-color="#0d1117"/></linearGradient>',
     f'<clipPath id="bar"><rect x="{PAD}" y="118" width="{W-2*PAD}" height="14" rx="7"/></clipPath></defs>',
     f'<rect width="{W}" height="{H}" rx="14" fill="url(#bg)" stroke="#30363d"/>']
for i, (label, value) in enumerate([("repositories", everything), ("of them private", private), ("of them forks", forks), ("stars earned", stars), ("followers", user["followers"])]):
    x = PAD + i * 140
    o.append(f'<text x="{x}" y="62" {font} font-size="38" font-weight="700" fill="#e6edf3">{value}</text>')
    o.append(f'<text x="{x}" y="86" {font} font-size="14" fill="#8b949e">{label}</text>')
x = PAD
for name, n in shown:
    w = (W - 2 * PAD) * n / total
    o.append(f'<rect x="{x:.1f}" y="118" width="{w:.1f}" height="14" fill="{COLORS.get(name, "#8b949e")}" clip-path="url(#bar)"/>')
    x += w
for i, (name, n) in enumerate(shown):
    cx = PAD + (i % 4) * 178
    cy = 166 + (i // 4) * 26
    o.append(f'<circle cx="{cx+6}" cy="{cy-5}" r="6" fill="{COLORS.get(name, "#8b949e")}"/>')
    o.append(f'<text x="{cx+18}" y="{cy}" {font} font-size="13" fill="#c9d1d9">{name} {100*n/total:.1f}%</text>')
o.append(f'<text x="{PAD}" y="{H-12}" {font} font-size="11" fill="#6e7681">top languages across my public and private repositories; public part updated daily</text>')
o.append("</svg>")
open(os.path.join(HERE, "..", "assets", "stats.svg"), "w").write("\n".join(o))

# language badges with their share, written into README.md between the stack markers
BADGES = {"Rust": ("Rust", "dea584", "rust", "black"), "C": ("C", "555555", "c", "white"), "C++": ("C%2B%2B", "00599C", "cplusplus", "white"),
          "Cuda": ("CUDA", "76b900", "nvidia", "black"), "Python": ("Python", "3572A5", "python", "white"), "Shell": ("Shell", "89e051", "gnubash", "black"),
          "Zig": ("Zig", "ec915c", "zig", "black"), "Assembly": ("ASM", "6E4C13", "", "white")}
tags = []
for name, n in sorted(langs.items(), key=lambda kv: -kv[1]):
    if name in BADGES:
        label, color, logo, lc = BADGES[name]
        pct = 100 * n / total
        shown_pct = f"{pct:.1f}%25" if pct >= 0.1 else "%3C0.1%25"
        tags.append(f'<img alt="{label.replace("%2B", "+")} {"<0.1%" if pct < 0.1 else f"{pct:.1f}%"}" src="https://img.shields.io/badge/{label}-{shown_pct}-{color}?style=for-the-badge' + (f'&logo={logo}' if logo else '') + f'&logoColor={lc}">')
rd = os.path.join(HERE, "..", "README.md")
txt = open(rd).read()
a, b = "<!-- stack:start -->", "<!-- stack:end -->"
if a in txt and b in txt:
    txt = txt[:txt.index(a) + len(a)] + "\n" + " ".join(tags) + "\n" + txt[txt.index(b):]
    # the date in the image URL makes GitHub fetch the freshly built card instead of a cached one
    import datetime, re
    txt = re.sub(r"assets/stats\.svg(\?v=[\w-]*)?", "assets/stats.svg?v=" + datetime.date.today().isoformat(), txt)
    open(rd, "w").write(txt)
print(f"{everything} repos ({private} private, {forks} forks), {stars} stars, {user['followers']} followers; " + ", ".join(f"{k} {100*v/total:.0f}%" for k, v in shown))
