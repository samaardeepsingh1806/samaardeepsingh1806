"""Generates analytics/*.svg from real GitHub data. Run by .github/workflows/analytics.yml.
Needs env GH_TOKEN (the workflow passes the built-in GITHUB_TOKEN). Standard library only.
  python3 tools/generate_analytics.py            -> real data (needs GH_TOKEN)
  python3 tools/generate_analytics.py --placeholder -> 'awaiting first run' cards
  python3 tools/generate_analytics.py --demo DIR -> synthetic layout test written to DIR (never commit)"""
import json, os, sys, urllib.request, urllib.parse, datetime, random
USER = "samaardeepsingh1806"
B, S, R = "#080808", "#CDCBCA", "#D41514"
F = "font-family=\"'Segoe UI','Helvetica Neue',Arial,sans-serif\""
LC = [R, S, "#8f8d8c", "#8a1a19", "#5f5d5c", "#e86a69"]

def api(path, data=None):
    tok = os.environ.get("GH_TOKEN")
    if not tok: sys.exit("GH_TOKEN is not set")
    req = urllib.request.Request("https://api.github.com" + path, headers={"Authorization": "Bearer " + tok, "Accept": "application/vnd.github+json", "User-Agent": "redline-analytics"})
    if data is not None:
        req.data = json.dumps(data).encode(); req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)

def fetch():
    q = "query($l:String!){user(login:$l){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"
    res = api("/graphql", {"query": q, "variables": {"l": USER}})
    if "errors" in res: sys.exit(str(res["errors"]))
    cal = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [d for wk in cal["weeks"] for d in wk["contributionDays"]]
    repos, page = [], 1
    while True:
        chunk = api(f"/users/{USER}/repos?per_page=100&type=owner&page={page}")
        repos += chunk
        if len(chunk) < 100: break
        page += 1
    own = [r for r in repos if not r["fork"]]
    langs = {}
    for r in own:
        for k, v in api(f"/repos/{USER}/{r['name']}/languages").items(): langs[k] = langs.get(k, 0) + v
    cnt = lambda qq: api("/search/issues?q=" + urllib.parse.quote(qq) + "&per_page=1")["total_count"]
    return dict(days=days, total=cal["totalContributions"], stars=sum(r["stargazers_count"] for r in own), repos=len(own),
                commits=api("/search/commits?q=" + urllib.parse.quote("author:" + USER) + "&per_page=1")["total_count"],
                prs=cnt(f"author:{USER} type:pr"), issues=cnt(f"author:{USER} type:issue"), langs=langs,
                updated=datetime.datetime.utcnow().strftime("%d %b %Y"))

def streaks(days):
    cs = [d["contributionCount"] for d in days]
    lo = cur = 0
    for c in cs:
        cur = cur + 1 if c > 0 else 0; lo = max(lo, cur)
    i = len(cs) - 1
    if i >= 0 and cs[i] == 0: i -= 1
    c = 0
    while i >= 0 and cs[i] > 0: c += 1; i -= 1
    return c, lo

def frame(W, H, title, slug, note):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><title>{title}</title>
<defs><linearGradient id="rlA-{slug}-b" spreadMethod="reflect"><stop offset="0" stop-color="#6e6c6b"/><stop offset=".3" stop-color="{S}"/><stop offset=".5" stop-color="{R}"/><stop offset=".7" stop-color="{S}"/><stop offset="1" stop-color="#6e6c6b"/><animateTransform attributeName="gradientTransform" type="translate" from="-1" to="1" dur="9s" repeatCount="indefinite"/></linearGradient>
<radialGradient id="rlA-{slug}-a" cx="0" cy="0" r="1"><stop offset="0" stop-color="{R}" stop-opacity=".2"/><stop offset="1" stop-color="{R}" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" rx="14" fill="{B}"/><rect width="{W}" height="{H}" rx="14" fill="url(#rlA-{slug}-a)"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="13" fill="none" stroke="url(#rlA-{slug}-b)" stroke-width="1.6"/>
<rect x="24" y="22" width="8" height="8" fill="{R}"><animate attributeName="opacity" values="1;.3;1" dur="2.4s" repeatCount="indefinite"/></rect>
<text x="42" y="31" font-size="14" letter-spacing="4" fill="{R}" {F}>{title}</text><text x="{W-24}" y="31" text-anchor="end" font-size="12" fill="{S}" fill-opacity=".6" {F}>{note}</text>
<rect x="24" y="44" width="{W-48}" height="1" fill="{S}" fill-opacity=".18"/>'''

def metrics(slug, title, items, note):
    n = len(items); W = 800; H = 170; cw = (W - 48) / n
    s = frame(W, H, title, slug, note)
    for i, (lab, val) in enumerate(items):
        cx = 24 + cw * i + cw / 2
        s += f'<text x="{cx}" y="108" text-anchor="middle" font-size="40" font-weight="800" fill="{S}" {F}>{val}</text><text x="{cx}" y="138" text-anchor="middle" font-size="12" letter-spacing="2" fill="{R}" {F}>{lab}</text>'
        if i: s += f'<rect x="{24+cw*i}" y="66" width="1" height="86" fill="{S}" fill-opacity=".15"/>'
    return s + "</svg>"

def fmt(v): return f"{v:,}" if isinstance(v, int) else v

def build(d, out):
    ph = d is None
    note = "AWAITING FIRST ACTIONS RUN" if ph else "UPDATED " + d["updated"].upper()
    g = (lambda k: "—") if ph else (lambda k: fmt(d[k]))
    open(f"{out}/stats.svg", "w").write(metrics("st", "GITHUB.STATS", [("STARS", g("stars")), ("COMMITS", g("commits")), ("PULL REQUESTS", g("prs")), ("ISSUES", g("issues")), ("REPOSITORIES", g("repos"))], note))
    if ph: cur = lo = tot = "—"
    else: c, l = streaks(d["days"]); cur, lo, tot = f"{c} d", f"{l} d", fmt(d["total"])
    open(f"{out}/streak.svg", "w").write(metrics("sk", "CONTRIBUTION.STREAK", [("CONTRIBUTIONS · LAST 12 MONTHS", tot), ("CURRENT STREAK", cur), ("LONGEST STREAK · 12 MONTHS", lo)], note))
    # languages
    W = 800; rows = [] if ph else sorted(d["langs"].items(), key=lambda x: -x[1])[:6]
    H = 130 + max(len(rows), 1) * 30
    s = frame(W, H, "MOST.USED.LANGUAGES", "lg", note)
    if ph: s += f'<text x="32" y="90" font-size="15" fill="{S}" fill-opacity=".7" {F}>Language data appears after the first workflow run.</text>'
    else:
        tot_b = sum(v for _, v in rows) or 1; x = 32
        for i, (k, v) in enumerate(rows):
            wd = 736 * v / tot_b
            s += f'<rect x="{x:.1f}" y="62" width="{max(wd-2,1):.1f}" height="14" rx="3" fill="{LC[i]}"/>'; x += wd
        for i, (k, v) in enumerate(rows):
            y = 112 + i * 30
            s += f'<circle cx="40" cy="{y-5}" r="6" fill="{LC[i]}"/><text x="58" y="{y}" font-size="16" fill="{S}" {F}>{k}</text><text x="768" y="{y}" text-anchor="end" font-size="16" fill="{S}" fill-opacity=".8" {F}>{100*v/tot_b:.1f}%</text>'
    open(f"{out}/languages.svg", "w").write(s + "</svg>")
    # activity graph (last 90 days)
    W, H = 800, 290; s = frame(W, H, "CONTRIBUTION.ACTIVITY", "ac", note + (" · LAST 90 DAYS" if not ph else ""))
    x0, x1, y0, y1 = 64, 768, 70, 236
    for i in range(5):
        y = y0 + (y1 - y0) * i / 4
        s += f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{S}" stroke-opacity=".1"/>'
    if ph:
        s += f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{R}" stroke-dasharray="6 8" stroke-opacity=".6"/><text x="400" y="150" text-anchor="middle" font-size="15" fill="{S}" fill-opacity=".7" {F}>Activity graph appears after the first workflow run.</text>'
    else:
        ds = d["days"][-90:]; mx = max([x["contributionCount"] for x in ds] + [1])
        pts = [(x0 + (x1 - x0) * i / (len(ds) - 1), y1 - (y1 - y0) * x["contributionCount"] / mx) for i, x in enumerate(ds)]
        line = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
        s += f'<defs><linearGradient id="rlA-ac-f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{R}" stop-opacity=".45"/><stop offset="1" stop-color="{R}" stop-opacity="0"/></linearGradient></defs>'
        s += f'<polygon points="{x0},{y1} {line} {x1},{y1}" fill="url(#rlA-ac-f)"/><polyline points="{line}" fill="none" stroke="{R}" stroke-width="2.2" stroke-linejoin="round"/>'
        for i in range(5):
            s += f'<text x="{x0-10}" y="{y1-(y1-y0)*i/4+4:.1f}" text-anchor="end" font-size="12" fill="{S}" {F}>{round(mx*i/4)}</text>'
        for i in (0, 30, 60, 89):
            s += f'<text x="{pts[i][0]:.1f}" y="262" text-anchor="middle" font-size="12" fill="{S}" {F}>{ds[i]["date"][5:]}</text>'
    open(f"{out}/activity.svg", "w").write(s + "</svg>")

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    a = sys.argv[1:]
    if a[:1] == ["--demo"]:
        os.makedirs(a[1], exist_ok=True); random.seed(3); t = datetime.date.today()
        days = [{"date": str(t - datetime.timedelta(days=364 - i)), "contributionCount": random.choice([0, 0, 1, 2, 4, 7])} for i in range(365)]
        build(dict(days=days, total=sum(x["contributionCount"] for x in days), stars=4, repos=9, commits=210, prs=3, issues=1, langs={"Python": 61000, "JavaScript": 20000, "Jupyter Notebook": 9000, "CSS": 3000, "HTML": 2000}, updated="DEMO"), a[1])
    elif a[:1] == ["--placeholder"]:
        os.makedirs("analytics", exist_ok=True); build(None, "analytics")
    else:
        os.makedirs("analytics", exist_ok=True); build(fetch(), "analytics")
    print("done")
