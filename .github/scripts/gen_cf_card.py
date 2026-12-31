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
    "newbie": "#9CA3AF", "pupil": "#22C55E", "specialist": "#06B6D4",
    "expert": "#3B82F6", "candidate master": "#C084FC", "master": "#F59E0B",
    "international master": "#F97316", "grandmaster": "#EF4444",
}

info = fetch_json(f"https://codeforces.com/api/user.info?handles={HANDLE}")["result"][0]
subs = fetch_json(f"https://codeforces.com/api/user.status?handle={HANDLE}")["result"]
ratings = fetch_json(f"https://codeforces.com/api/user.rating?handle={HANDLE}")["result"]

solved = {}
for s in subs:
    if s.get("verdict") == "OK":
        p = s["problem"]
        key = (p.get("contestId"), p.get("index"), p.get("name"))
        solved[key] = p.get("tags", [])

tag_counts = Counter(t for tags in solved.values() for t in tags).most_common(3)
rating = info.get("rating", 0)
max_rating = info.get("maxRating", 0)
rank = info.get("rank", "unrated")
rank_color = RANK_COLORS.get(rank.lower(), "#A855F7")
since_year = datetime.datetime.fromtimestamp(info.get("registrationTimeSeconds", 0), tz=datetime.timezone.utc).year
avatar_uri = get_avatar_data_uri(info.get("titlePhoto", ""))

pills = []
px = 215
for tag, cnt in tag_counts:
    label = f"{tag} ({cnt})"
    w = max(72, len(label) * 6.8 + 16)
    pills.append(
        f'<rect x="{px:.1f}" y="150" width="{w:.1f}" height="22" rx="6" fill="#161B22" stroke="#7B2CBF" stroke-opacity="0.65"/>'
        f'<text x="{px + w/2:.1f}" y="165" text-anchor="middle" fill="#E2E8F0" font-size="10.5" font-family="Segoe UI, Ubuntu, sans-serif">{html.escape(label)}</text>'
    )
    px += w + 8

svg = f'''<svg width="560" height="195" viewBox="0 0 560 195" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="560" y2="195" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0D1117"/>
      <stop offset="100%" stop-color="#131022"/>
    </linearGradient>
    <linearGradient id="ringGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#A855F7"/>
      <stop offset="100%" stop-color="#00B4D8"/>
    </linearGradient>
    <clipPath id="avClip"><circle cx="96" cy="84" r="46"/></clipPath>
  </defs>

  <rect x="1" y="1" width="558" height="193" rx="14" fill="url(#bgGrad)" stroke="url(#ringGrad)" stroke-width="1.5"/>

  <!-- Avatar tron + vien phat sang Solo Leveling -->
  <circle cx="96" cy="84" r="50" fill="none" stroke="url(#ringGrad)" stroke-width="3"/>
  <circle cx="96" cy="84" r="46" fill="#161B22"/>
  <image href="{avatar_uri}" x="50" y="38" width="92" height="92" preserveAspectRatio="xMidYMid slice" clip-path="url(#avClip)"/>

  <text x="96" y="154" text-anchor="middle" fill="#FFFFFF" font-size="14" font-weight="700" font-family="Segoe UI, Ubuntu, sans-serif">{html.escape(HANDLE)}</text>
  <text x="96" y="173" text-anchor="middle" fill="{rank_color}" font-size="12" font-weight="600" font-family="Segoe UI, Ubuntu, sans-serif">{html.escape(rank.title())} • Since {since_year}</text>

  <!-- Tieu de goc phai -->
  <text x="215" y="36" fill="#A855F7" font-size="15" font-weight="700" font-family="Segoe UI, Ubuntu, sans-serif">⚔️ CODEFORCES HUNTER STATS</text>
  <line x1="215" y1="46" x2="535" y2="46" stroke="#7B2CBF" stroke-opacity="0.45" stroke-width="1"/>

  <!-- 3 o thong so chinh -->
  <rect x="215" y="60" width="98" height="62" rx="10" fill="#161B22" stroke="#30363D"/>
  <text x="264" y="80" text-anchor="middle" fill="#94A3B8" font-size="10" font-weight="600" font-family="Segoe UI, Ubuntu, sans-serif">RATING</text>
  <text x="264" y="103" text-anchor="middle" fill="#00B4D8" font-size="20" font-weight="700" font-family="Segoe UI, Ubuntu, sans-serif">{rating}</text>
  <text x="264" y="116" text-anchor="middle" fill="#64748B" font-size="9.5" font-family="Segoe UI, Ubuntu, sans-serif">Max: {max_rating}</text>

  <rect x="326" y="60" width="98" height="62" rx="10" fill="#161B22" stroke="#30363D"/>
  <text x="375" y="80" text-anchor="middle" fill="#94A3B8" font-size="10" font-weight="600" font-family="Segoe UI, Ubuntu, sans-serif">SOLVED</text>
  <text x="375" y="103" text-anchor="middle" fill="#A855F7" font-size="20" font-weight="700" font-family="Segoe UI, Ubuntu, sans-serif">{len(solved)}</text>
  <text x="375" y="116" text-anchor="middle" fill="#64748B" font-size="9.5" font-family="Segoe UI, Ubuntu, sans-serif">Problems</text>

  <rect x="437" y="60" width="98" height="62" rx="10" fill="#161B22" stroke="#30363D"/>
  <text x="486" y="80" text-anchor="middle" fill="#94A3B8" font-size="10" font-weight="600" font-family="Segoe UI, Ubuntu, sans-serif">CONTESTS</text>
  <text x="486" y="103" text-anchor="middle" fill="#22C55E" font-size="20" font-weight="700" font-family="Segoe UI, Ubuntu, sans-serif">{len(ratings)}</text>
  <text x="486" y="116" text-anchor="middle" fill="#64748B" font-size="9.5" font-family="Segoe UI, Ubuntu, sans-serif">Rated</text>

  <text x="215" y="142" fill="#94A3B8" font-size="10" font-weight="600" font-family="Segoe UI, Ubuntu, sans-serif">TOP SKILLS</text>
  {"".join(pills)}
</svg>'''

with open(OUT_SVG, "w", encoding="utf-8") as f:
    f.write(svg)
print("Generated", OUT_SVG)