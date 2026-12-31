import base64, datetime, html, json, os, urllib.request
from collections import Counter

HANDLE = "Loi_shadow1412"
OUT_SVG = ".github/assets/codeforces-card.svg"
LOCAL_AVATAR = ".github/assets/cf_avatar.jpg"

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

def get_avatar_data_uri(photo_url):
    raw = None
    try:
        req = urllib.request.Request(photo_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            data = r.read()
        if data[:2] == b"\xff\xd8" or data[:8] == b"\x89PNG\r\n\x1a\n":
            raw = data
    except Exception:
        pass
    if raw is None and os.path.exists(LOCAL_AVATAR):
        with open(LOCAL_AVATAR, "rb") as f:
            raw = f.read()
    if not raw:
        return ""
    mime = "image/png" if raw[:8] == b"\x89PNG\r\n\x1a\n" else "image/jpeg"
    return f"data:{mime};base64,{base64.b64encode(raw).decode('ascii')}"

RANK_COLORS = {
    "newbie": "#8B949E", "pupil": "#3FB950", "specialist": "#39C5CF",
    "expert": "#58A6FF", "candidate master": "#BC8CFF", "master": "#D29922",
    "international master": "#F0883E", "grandmaster": "#F85149",
}

info = fetch_json(f"https://codeforces.com/api/user.info?handles={HANDLE}")["result"][0]
subs = fetch_json(f"https://codeforces.com/api/user.status?handle={HANDLE}")["result"]
ratings = fetch_json(f"https://codeforces.com/api/user.rating?handle={HANDLE}")["result"]

solved = {}
for s in subs:
    if s.get("verdict") == "OK":
        p = s["problem"]
        solved[(p.get("contestId"), p.get("index"), p.get("name"))] = p.get("tags", [])

top_tags = Counter(t for tags in solved.values() for t in tags).most_common(4)
rating = info.get("rating", 0)
max_rating = info.get("maxRating", 0)
rank = info.get("rank", "unrated")
rank_color = RANK_COLORS.get(rank.lower(), "#A855F7")
since_year = datetime.datetime.fromtimestamp(info.get("registrationTimeSeconds", 0), tz=datetime.timezone.utc).year
avatar_uri = get_avatar_data_uri(info.get("titlePhoto", ""))

# Mini rating sparkline (x: 396..514, y: 50..86)
vals = [r["newRating"] for r in ratings] if ratings else [rating]
if len(vals) == 1:
    vals = [vals[0], vals[0]]
lo, hi = min(vals), max(vals)
span = max(hi - lo, 100)
pts = []
for i, v in enumerate(vals):
    x = 398 + (114.0 * i / (len(vals) - 1))
    y = 84 - (32.0 * (v - lo) / span)
    pts.append((x, y))
poly_str = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
area_str = f"{pts[0][0]:.1f},88 " + poly_str + f" {pts[-1][0]:.1f},88"
dots_svg = "".join(
    f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{"3" if i == len(pts)-1 else "2"}" fill="#A855F7" stroke="#0D1117" stroke-width="1.2"/>'
    for i, (x, y) in enumerate(pts)
)

# Segmented tag bar (x: 176, w: 340) + 2x2 legend
bar_colors = ["#A855F7", "#38BDF8", "#3FB950", "#8B949E"]
total_tag = sum(c for _, c in top_tags) or 1
bar_rects, legend_items = [], []
bx = 176.0
for idx, (tag, cnt) in enumerate(top_tags):
    col = bar_colors[idx % len(bar_colors)]
    bw = 340.0 * cnt / total_tag
    bar_rects.append(f'<rect x="{bx:.1f}" y="108" width="{bw:.1f}" height="7" fill="{col}"/>')
    bx += bw
    lx = 176 if idx % 2 == 0 else 354
    ly = 134 if idx < 2 else 153
    short_tag = tag if len(tag) <= 16 else tag[:15] + "…"
    legend_items.append(
        f'<circle cx="{lx + 3}" cy="{ly - 3.5}" r="3.2" fill="{col}"/>'
        f'<text x="{lx + 12}" y="{ly}" fill="#C9D1D9" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">{html.escape(short_tag)}</text>'
        f'<text x="{lx + 158}" y="{ly}" text-anchor="end" fill="#6E7681" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">{cnt}</text>'
    )

svg = f'''<svg width="540" height="176" viewBox="0 0 540 176" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="avClip"><circle cx="77" cy="68" r="36"/></clipPath>
    <clipPath id="barClip"><rect x="176" y="108" width="340" height="7" rx="3.5"/></clipPath>
    <linearGradient id="sparkFill" x1="0" y1="50" x2="0" y2="88" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#A855F7" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#A855F7" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <rect x="0.5" y="0.5" width="539" height="175" rx="10" fill="#0D1117" stroke="#30363D"/>

  <!-- Left: Avatar + Handle -->
  <circle cx="77" cy="68" r="40" fill="none" stroke="{rank_color}" stroke-width="2" stroke-opacity="0.85"/>
  <circle cx="77" cy="68" r="36" fill="#161B22"/>
  <image href="{avatar_uri}" x="41" y="32" width="72" height="72" preserveAspectRatio="xMidYMid slice" clip-path="url(#avClip)"/>
  <text x="77" y="128" text-anchor="middle" fill="#F0F6FC" font-size="13" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">{html.escape(HANDLE)}</text>
  <text x="77" y="146" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">
    <tspan fill="{rank_color}" font-weight="600">{html.escape(rank.title())}</tspan>
    <tspan fill="#6E7681"> · {since_year}</tspan>
  </text>

  <!-- Subtle vertical divider -->
  <line x1="154" y1="20" x2="154" y2="156" stroke="#21262D" stroke-width="1"/>

  <!-- Header: Official 3-bar Codeforces icon + Max rating -->
  <rect x="176" y="25" width="3.5" height="8" rx="0.8" fill="#FACC15"/>
  <rect x="181" y="21" width="3.5" height="12" rx="0.8" fill="#3B82F6"/>
  <rect x="186" y="27" width="3.5" height="6" rx="0.8" fill="#EF4444"/>
  <text x="197" y="32" fill="#8B949E" font-size="10.5" font-weight="600" letter-spacing="1.2" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">CODEFORCES</text>
  <text x="516" y="32" text-anchor="end" fill="#6E7681" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">max {max_rating}</text>

  <!-- Hero KPIs (clean typographic, no nested boxes) -->
  <text x="176" y="72" fill="{rank_color}" font-size="23" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">{rating}</text>
  <text x="176" y="88" fill="#6E7681" font-size="9.5" letter-spacing="0.8" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">RATING</text>

  <text x="256" y="72" fill="#F0F6FC" font-size="23" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">{len(solved)}</text>
  <text x="256" y="88" fill="#6E7681" font-size="9.5" letter-spacing="0.8" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">SOLVED</text>

  <text x="322" y="72" fill="#F0F6FC" font-size="23" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">{len(ratings)}</text>
  <text x="322" y="88" fill="#6E7681" font-size="9.5" letter-spacing="0.8" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">CONTESTS</text>

  <!-- Live Rating Sparkline -->
  <polygon points="{area_str}" fill="url(#sparkFill)"/>
  <polyline points="{poly_str}" fill="none" stroke="#A855F7" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  {dots_svg}

  <!-- Top Tags segmented bar + legend -->
  <g clip-path="url(#barClip)">{"".join(bar_rects)}</g>
  {"".join(legend_items)}
</svg>'''

with open(OUT_SVG, "w", encoding="utf-8") as f:
    f.write(svg)
print("Generated sleek", OUT_SVG)