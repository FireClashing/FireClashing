"""Builds assets/chess.svg (a dark card with your live chess ratings).
Usage: python scripts/chess_card.py <chess_username> <output.svg>
Tries Chess.com first, then Lichess. If both fail, the old card is left untouched."""
import json, sys, urllib.request
from xml.sax.saxutils import escape

UA = {"User-Agent": "profile-readme-chess-card (github.com/FireClashing)"}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
        return json.load(r)

def chesscom(u):
    d = get(f"https://api.chess.com/pub/player/{u.lower()}/stats")
    out = []
    for key, name in (("chess_rapid", "RAPID"), ("chess_blitz", "BLITZ"), ("chess_bullet", "BULLET")):
        r = d.get(key, {}).get("last", {}).get("rating")
        if r:
            out.append((name, r))
    return "Chess.com", out

def lichess(u):
    d = get(f"https://lichess.org/api/user/{u}")
    out = []
    for key in ("rapid", "blitz", "bullet", "classical"):
        p = d.get("perfs", {}).get(key, {})
        if p.get("games"):
            out.append((key.upper(), p["rating"]))
    return "Lichess", out

def fetch(u):
    for fn in (chesscom, lichess):
        try:
            site, modes = fn(u)
            if modes:
                return site, modes[:3]
        except Exception as e:
            print(f"{fn.__name__} failed: {e}", file=sys.stderr)
    return None

def svg(user, site, modes):
    w, h = 495, 150
    col = w // max(len(modes), 1)
    cells = ""
    for i, (name, rating) in enumerate(modes):
        x = i * col + col // 2
        cells += (f'<text x="{x}" y="92" text-anchor="middle" font-size="40" font-weight="700" fill="#1de9c8">{rating}</text>'
                  f'<text x="{x}" y="116" text-anchor="middle" font-size="12" letter-spacing="2" fill="#7d92a1">{escape(name)}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Chess ratings of {escape(user)}">
<style>text{{font-family:'Segoe UI',Helvetica,Arial,sans-serif}}</style>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="8" fill="#050811" stroke="#1a2a3a"/>
<text x="22" y="34" font-size="15" font-weight="600" fill="#ffffff">&gt; Live chess rating</text>
<text x="{w-22}" y="34" text-anchor="end" font-size="12" fill="#7d92a1">{escape(user)} · {escape(site)}</text>
<line x1="22" y1="46" x2="{w-22}" y2="46" stroke="#1a2a3a"/>
{cells}
</svg>
'''

if __name__ == "__main__":
    user, out = sys.argv[1], sys.argv[2]
    res = fetch(user)
    if not res:
        print("No data; keeping the existing card.", file=sys.stderr); sys.exit(0)
    site, modes = res
    open(out, "w", encoding="utf-8").write(svg(user, site, modes))
    print("wrote", out, modes)
