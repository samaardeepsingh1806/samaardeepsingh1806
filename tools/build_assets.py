"""Builds every SVG in the REDLINE 3.0 profile. Run from the repo root: python3 tools/build_assets.py"""
import re, os
B, S, R = "#080808", "#CDCBCA", "#D41514"
F = "font-family=\"'Segoe UI','Helvetica Neue',Arial,sans-serif\""
M = "font-family=\"'SFMono-Regular',Menlo,Consolas,'Courier New',monospace\""
CO = "font-family=\"'Courier New',Courier,'Liberation Mono',monospace\""
def w(path, s):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write(s)

# ---------- logo embedding ----------
def raw(name):
    return open(f"logos/{name}.svg", encoding="utf-8").read()
def logo(name, x, y, size, pre, light=False):
    s = raw(name)
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    inner = re.sub(r"^.*?<svg[^>]*>", "", s, flags=re.S)
    inner = re.sub(r"</svg>\s*$", "", inner)
    inner = re.sub(r"<title>.*?</title>", "", inner)
    for i in set(re.findall(r'\bid="([^"]+)"', inner)):
        inner = inner.replace(f'id="{i}"', f'id="{pre}{i}"').replace(f"url(#{i})", f"url(#{pre}{i})").replace(f'href="#{i}"', f'href="#{pre}{i}"')
    if light:
        inner = inner.replace("#181616", "#F2F0EF")
        if "fill=" not in inner[:60]: inner = f'<g fill="#F2F0EF">{inner}</g>'
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{vb}">{inner}</svg>'
def octocat(x, y, size, pre):
    s = raw("github-simpleicons")
    d = re.search(r' d="([^"]+)"', s).group(1)
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 24 24"><path fill="#F2F0EF" d="{d}"/></svg>'

# ---------- panel chrome ----------
def head(W, H, title, lab, slug):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{lab}"><title>{lab}</title>
<defs><linearGradient id="rlP-{slug}-b" x1="0" y1="0" x2="1" y2="0" spreadMethod="reflect"><stop offset="0" stop-color="#6e6c6b"/><stop offset=".3" stop-color="{S}"/><stop offset=".5" stop-color="{R}"/><stop offset=".7" stop-color="{S}"/><stop offset="1" stop-color="#6e6c6b"/><animateTransform attributeName="gradientTransform" type="translate" from="-1" to="1" dur="9s" repeatCount="indefinite"/></linearGradient>
<radialGradient id="rlP-{slug}-a" cx="0" cy="0" r="1"><stop offset="0" stop-color="{R}" stop-opacity=".22"/><stop offset="1" stop-color="{R}" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" rx="14" fill="{B}"/><rect width="{W}" height="{H}" rx="14" fill="url(#rlP-{slug}-a)"/>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="13" fill="none" stroke="url(#rlP-{slug}-b)" stroke-width="1.6"/>
<rect x="24" y="22" width="8" height="8" fill="{R}"><animate attributeName="opacity" values="1;.3;1" dur="2.4s" repeatCount="indefinite"/></rect>
<text x="42" y="31" font-size="14" letter-spacing="4" fill="{R}" {F}>{title}</text>
<rect x="24" y="44" width="{W-48}" height="1" fill="{S}" fill-opacity=".18"/>'''

# ---------- typing (single cursor) ----------
phr = ["Software Engineering Enthusiast", "Full Stack Developer", "AI & Machine Learning Explorer", "Exploring Generative AI & RAG", "Building Beyond Limits", "Open to 2027 Opportunities"]
FS = 28; CW = FS * 0.6
t = 0.0; clips = []; cur = []; slots = []
for i, p in enumerate(phr):
    n = len(p); x0 = round((800 - n * CW) / 2, 2); ev = [(t, 0)]
    cur.append((t, x0))
    for k in range(1, n + 1):
        tt = t + k * 0.075; ev.append((tt, k)); cur.append((tt, x0 + k * CW))
    t = t + n * 0.075 + 1.6
    for k in range(n - 1, -1, -1):
        tt = t + (n - k) * 0.03; ev.append((tt, k)); cur.append((tt, x0 + k * CW))
    t = t + n * 0.03 + 0.45
    clips.append((p, n, x0, ev))
T = round(t, 2)
def kt(evs):
    ts = [0.0] + [round(e[0] / T, 5) for e in evs[1:]]
    return ts
defs = ""; body = ""
for i, (p, n, x0, ev) in enumerate(clips):
    times = [0.0] + [round(e[0] / T, 5) for e in ev] if ev[0][0] > 0 else [round(e[0] / T, 5) for e in ev]
    vals = [0] + [round(e[1] * CW, 2) for e in ev] if ev[0][0] > 0 else [round(e[1] * CW, 2) for e in ev]
    if ev[0][0] > 0:
        times = [0.0, round(ev[0][0] / T + 0.00001, 5)] + times[2:]
    times = sorted(set(times)) if len(set(times)) == len(times) else times
    base = round(n * CW, 2) if i == 0 else 0
    defs += f'<clipPath id="rlT-c{i}"><rect x="{x0}" y="0" width="{base}" height="70"><animate attributeName="width" calcMode="discrete" dur="{T}s" repeatCount="indefinite" keyTimes="{";".join(str(x) for x in times)}" values="{";".join(str(v) for v in vals)}"/></rect></clipPath>'
    esc = p.replace("&", "&amp;")
    body += f'<text x="{x0}" y="46" font-size="{FS}" font-weight="700" clip-path="url(#rlT-c{i})" fill="url(#rlT-m)" {CO} xml:space="preserve">{esc}</text>'
ct = [0.0]; cv = [cur[0][1]]
for tt, xx in cur[1:]:
    r = round(tt / T, 5)
    if r <= ct[-1]: r = round(ct[-1] + 0.00001, 5)
    ct.append(r); cv.append(round(xx, 2))
x_end0 = round(clips[0][2] + clips[0][1] * CW, 2)
w("typing-intro.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 70" role="img" aria-label="Software Engineering Enthusiast, Full Stack Developer, AI and Machine Learning Explorer, Exploring Generative AI and RAG, Building Beyond Limits, Open to 2027 Opportunities">
<title>Samardeep Singh - typing introduction</title><defs>{defs}
<linearGradient id="rlT-m" x1="0" x2="1" spreadMethod="reflect"><stop offset="0" stop-color="#9c9a99"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="{S}"/><animateTransform attributeName="gradientTransform" type="translate" from="-1" to="1" dur="6s" repeatCount="indefinite"/></linearGradient></defs>
<rect width="800" height="70" rx="12" fill="{B}"/><rect x=".75" y=".75" width="798.5" height="68.5" rx="11" fill="none" stroke="{S}" stroke-opacity=".3" stroke-width="1.5"/>
<rect x="1" y="66" width="798" height="2" fill="{R}" fill-opacity=".5"/>
{body}
<g><animate attributeName="opacity" calcMode="discrete" values="1;0" keyTimes="0;.5" dur="1s" repeatCount="indefinite"/>
<rect y="16" width="3" height="38" rx="1" fill="{R}" x="{x_end0}"><animate attributeName="x" calcMode="discrete" dur="{T}s" repeatCount="indefinite" keyTimes="{";".join(str(x) for x in ct)}" values="{";".join(str(v) for v in cv)}"/></rect></g>
</svg>''')

# ---------- divider ----------
w("section-divider.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 24" role="img" aria-label="Section divider">
<defs><linearGradient id="rlD-g" x1="0" x2="1"><stop offset="0" stop-color="{R}" stop-opacity="0"/><stop offset=".5" stop-color="{R}"/><stop offset="1" stop-color="{R}" stop-opacity="0"/></linearGradient>
<linearGradient id="rlD-s" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
<rect x="60" y="11" width="880" height="2" fill="url(#rlD-g)" opacity=".55"/>
<rect x="40" y="10" width="120" height="4" rx="2" fill="url(#rlD-s)" opacity=".8"><animate attributeName="x" from="40" to="840" dur="4s" repeatCount="indefinite"/></rect>
<path d="M500 3L509 12L500 21L491 12Z" fill="{B}" stroke="{R}" stroke-width="1.5"/></svg>''')

# ---------- identity ----------
rows = [("EDUCATION", "B.Tech CSE (AI &amp; ML)", 0), ("UNIVERSITY", "Manav Rachna International Institute of Research and Studies", 570),
        ("GRADUATION", "2027", 0), ("FOCUS", "Software Engineering · MERN Stack Development", 0),
        ("EXPERIENCE", "Web Development and MERN Stack internships", 0), ("EXPLORING", "Generative AI, RAG, System Design", 0)]
H = 64 + len(rows) * 44 + 58
s = head(800, H, "DEVELOPER.IDENTITY", "Developer identity dashboard", "id")
for i, (k, v, tl) in enumerate(rows):
    y = 80 + i * 44
    tla = f' textLength="{tl}" lengthAdjust="spacingAndGlyphs"' if tl else ""
    s += f'<text x="32" y="{y}" font-size="14" letter-spacing="3" fill="{S}" fill-opacity=".6" {F}>{k}</text><text x="196" y="{y}" font-size="16" fill="{S}" {M}{tla}>{v}</text><rect x="32" y="{y+14}" width="736" height="1" fill="{S}" fill-opacity=".08"/>'
y = 80 + len(rows) * 44
s += f'<circle cx="40" cy="{y-5}" r="6" fill="{R}"><animate attributeName="r" values="6;9;6" dur="2s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;.4;1" dur="2s" repeatCount="indefinite"/></circle><text x="58" y="{y}" font-size="14" letter-spacing="3" fill="{S}" fill-opacity=".6" {F}>STATUS</text><text x="196" y="{y}" font-size="16" font-weight="700" fill="{R}" {M}>Open to internships and 2027 opportunities</text></svg>'
w("developer-identity.svg", s)

# ---------- arsenal ----------
def sqlglyph(x, y):
    return f'<g transform="translate({x+14} {y+12})" fill="none" stroke="{S}" stroke-width="2.2"><ellipse cx="26" cy="8" rx="20" ry="7"/><path d="M6 8v28c0 4 9 7 20 7s20-3 20-7V8"/><path d="M6 22c0 4 9 7 20 7s20-3 20-7" stroke="{R}"/></g>'
def restglyph(x, y):
    return f'<g transform="translate({x} {y})"><text x="40" y="38" text-anchor="middle" font-size="26" font-weight="800" fill="{R}" {M}>{{ }}</text><text x="40" y="58" text-anchor="middle" font-size="12" letter-spacing="2" fill="{S}" {F}>REST</text></g>'
cats = [("LANGUAGES", [("python-original", "Python", 0), ("c-original", "C", 0), ("cplusplus-original", "C++", 0), ("javascript-original", "JavaScript", 0), ("SQL", "SQL", 0)]),
        ("FRONTEND", [("html5-original", "HTML5", 0), ("css3-original", "CSS3", 0), ("react-original", "React.js", 0), ("tailwindcss-original", "Tailwind CSS", 0)]),
        ("BACKEND", [("nodejs-original", "Node.js", 0), ("express-original", "Express.js", 1), ("REST", "REST APIs", 0)]),
        ("DATABASES", [("mongodb-original", "MongoDB", 0), ("mysql-original", "MySQL", 0)]),
        ("AI / ML", [("scikitlearn-original", "Scikit-learn", 2), ("numpy-original", "NumPy", 0), ("pandas-original", "Pandas", 2), ("opencv-original", "OpenCV", 0), ("matplotlib-original", "Matplotlib", 0)]),
        ("DEV TOOLS", [("git-original", "Git", 0), ("github-original", "GitHub", 1), ("vscode-original", "VS Code", 0), ("googlecolab-original", "Colab", 0), ("azure-original", "Azure", 0)])]
RH = 124
H = 62 + len(cats) * RH
s = head(800, H, "TECHNOLOGY.ARSENAL", "Technology arsenal with official logos: Python, C, C++, JavaScript, SQL, HTML5, CSS3, React, Tailwind CSS, Node.js, Express, REST APIs, MongoDB, MySQL, Scikit-learn, NumPy, Pandas, OpenCV, Matplotlib, Git, GitHub, VS Code, Google Colab, Azure", "ar")
n = 0
for r, (c, items) in enumerate(cats):
    y = 62 + r * RH
    s += f'<text x="32" y="{y+46}" font-size="15" letter-spacing="3" fill="{R}" {F}>{c}</text>'
    for j, (key, nm, mode) in enumerate(items):
        x = 196 + j * 118
        s += f'<rect x="{x}" y="{y}" width="84" height="84" rx="16" fill="#0f0f0f" stroke="{R}" stroke-opacity=".5" stroke-width="1.4"><animate attributeName="stroke-opacity" values=".35;.9;.35" dur="5s" begin="{(n*0.37)%5:.2f}s" repeatCount="indefinite"/></rect>'
        if key == "SQL": s += sqlglyph(x, y)
        elif key == "REST": s += restglyph(x + 2, y + 2)
        else:
            if mode == 2: s += f'<rect x="{x+12}" y="{y+12}" width="60" height="60" rx="10" fill="#EDEBEA"/>'
            s += logo(key, x + 18, y + 18, 48, f"a{n}-", light=(mode == 1))
        s += f'<text x="{x+42}" y="{y+106}" text-anchor="middle" font-size="15" fill="{S}" {F}>{nm}</text>'
        n += 1
w("tech-arsenal.svg", s + "</svg>")

# ---------- experience ----------
ex = [("Web Development Intern", "Shadowfox Technologies", "June 2025 – July 2025", "Frontend development, portfolio website and e-commerce development."),
      ("MERN Stack Intern", "Soft Nexis Technology", "June 2026 – July 2026", "MongoDB, Express.js, React.js and Node.js.")]
H = 62 + len(ex) * 120 + 8
s = head(800, H, "EXPERIENCE.TIMELINE", "Experience: Web Development Intern at Shadowfox Technologies, June to July 2025; MERN Stack Intern at Soft Nexis Technology, June to July 2026", "ex")
s += f'<line x1="52" y1="96" x2="52" y2="{62+120+34}" stroke="{R}" stroke-width="2.5" stroke-dasharray="130" stroke-dashoffset="130"><animate attributeName="stroke-dashoffset" from="130" to="0" dur="1.6s" fill="freeze"/></line>'
for i, (ro, co, d, ds) in enumerate(ex):
    y = 84 + i * 120
    s += f'<circle cx="52" cy="{y+14}" r="12" fill="none" stroke="{R}" stroke-opacity=".4"><animate attributeName="r" values="9;15;9" dur="3s" begin="{i}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".9;0;.9" dur="3s" begin="{i}s" repeatCount="indefinite"/></circle><circle cx="52" cy="{y+14}" r="9" fill="{B}" stroke="{R}" stroke-width="2.5"/><circle cx="52" cy="{y+14}" r="3.5" fill="{S}"/>'
    s += f'<text x="86" y="{y+12}" font-size="23" font-weight="700" fill="{S}" {F}>{ro}</text><text x="86" y="{y+40}" font-size="18" fill="{S}" fill-opacity=".8" {F}>{co}</text><text x="86" y="{y+68}" font-size="15" fill="{R}" letter-spacing="1" {F}>{d.upper()}</text><text x="86" y="{y+90}" font-size="15" fill="{S}" fill-opacity=".6" {F}>{ds}</text>'
w("experience-timeline.svg", s + "</svg>")

# ---------- banners ----------
def banner(fn, title, lab, sub):
    s = head(800, 84, title, lab, fn.split(".")[0].replace("/", "-"))
    s += f'<text x="32" y="72" font-size="15" fill="{S}" fill-opacity=".7" {F}>{sub}</text></svg>'
    w(fn, s)
banner("project-showcase.svg", "SELECTED.PROJECTS", "Selected projects", "Five repositories. Click a card to open it on GitHub.")
banner("analytics/analytics-header.svg", "GITHUB.ANALYTICS", "GitHub analytics", "Generated from my GitHub data by a scheduled Actions workflow.")

# ---------- project cards ----------
def icon(k, cx, cy):
    g = {"med": f'<path d="M{cx-4} {cy-14}h8v10h10v8h-10v10h-8v-10h-10v-8h10Z" fill="none" stroke="{R}" stroke-width="2.2"/>',
         "scan": f'<circle cx="{cx-3}" cy="{cy-3}" r="11" fill="none" stroke="{R}" stroke-width="2.2"/><path d="M{cx+5} {cy+5}l9 9" stroke="{R}" stroke-width="2.6"/>',
         "bell": f'<path d="M{cx-16} {cy+12}C{cx-8} {cy+12} {cx-8} {cy-14} {cx} {cy-14}S{cx+8} {cy+12} {cx+16} {cy+12}" fill="none" stroke="{R}" stroke-width="2.2"/>',
         "api": f'<text x="{cx}" y="{cy+8}" text-anchor="middle" font-size="22" font-weight="800" fill="{R}" {M}>{{ }}</text>',
         "react": f'<circle cx="{cx}" cy="{cy}" r="3" fill="{R}"/>' + "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="15" ry="6" fill="none" stroke="{R}" stroke-width="1.8" transform="rotate({a} {cx} {cy})"/>' for a in (0, 60, 120))}
    return g[k]
pr = [("med", "Healthcare Decision Support System", ["Predicts disease risk to support healthcare professionals", "with data-driven insights."], ["python-original", "scikitlearn-original", "pandas-original"], "Python · Scikit-learn · Pandas", "AML_PBL_Healthcare_Decision_Support_System"),
      ("scan", "Fake Job Detection and Duplicate-Aware Evaluation", ["Detects fake job ads on the EMSCAD dataset and evaluates", "models with duplicate postings accounted for."], ["python-original", "scikitlearn-original", "pandas-original"], "Python · Scikit-learn · Pandas", "Fake-Job-Detection-and-Duplicate-Aware-Evaluation"),
      ("bell", "MLE vs Bayesian Parameter Estimation", ["Compares maximum likelihood and Bayesian estimation", "on simulated Gaussian data."], ["python-original", "numpy-original", "matplotlib-original"], "Python · NumPy · Matplotlib", "MLE-vs-Bayesian-Parameter-Estimation"),
      ("api", "Node.js CRUD REST API", ["REST API with full CRUD operations and input validation,", "built on Express and MongoDB."], ["nodejs-original", "express-original", "mongodb-original"], "Node.js · Express.js · MongoDB", "crud-api-nodejs"),
      ("react", "React Product Application", ["Product app built with React and Vite, with routing", "and toast notifications."], ["react-original", "vitejs-original", "javascript-original"], "React · Vite · JavaScript", "react-product-app")]
os.makedirs("projects", exist_ok=True)
for i, (ic, ti, ds, lg, st, repo) in enumerate(pr, 1):
    sl = f"p{i}"
    s = head(800, 200, "PROJECT.0" + str(i), f"{ti} - view repository on GitHub", sl)
    s = s.replace('<rect x="24" y="44" width="752" height="1" fill="#CDCBCA" fill-opacity=".18"/>', "")
    s += f'<rect x="28" y="62" width="64" height="64" rx="14" fill="#101010" stroke="{S}" stroke-opacity=".35"/>' + icon(ic, 60, 94)
    s += f'<text x="112" y="86" font-size="{22 if len(ti)<40 else 20}" font-weight="700" fill="{S}" {F}>{ti}</text>'
    s += f'<text x="112" y="112" font-size="15" fill="{S}" fill-opacity=".75" {F}>{ds[0]}</text><text x="112" y="132" font-size="15" fill="{S}" fill-opacity=".75" {F}>{ds[1]}</text>'
    for j, l in enumerate(lg):
        x = 32 + j * 48
        s += f'<rect x="{x}" y="146" width="40" height="40" rx="9" fill="#0f0f0f" stroke="{R}" stroke-opacity=".45"/>'
        if l in ("pandas-original", "scikitlearn-original"): s += f'<rect x="{x+5}" y="151" width="30" height="30" rx="6" fill="#EDEBEA"/>'
        s += logo(l, x + 8, 154, 24, f"{sl}{j}-", light=(l == "express-original"))
    s += f'<text x="186" y="171" font-size="14" fill="{R}" {M}>{st}</text>'
    s += f'<rect x="588" y="140" width="188" height="44" rx="10" fill="#101010" stroke="{R}" stroke-width="1.6"><animate attributeName="stroke-opacity" values="1;.45;1" dur="3.4s" repeatCount="indefinite"/></rect>' + octocat(604, 151, 22, "o") + f'<text x="636" y="167" font-size="12" font-weight="700" letter-spacing="1" textLength="126" lengthAdjust="spacingAndGlyphs" fill="#CDCBCA" font-family="Arial,sans-serif">VIEW REPOSITORY</text></svg>'
    w(f"projects/project-{i}.svg", s)

# ---------- certifications ----------
def mslogo(x, y, s_=40):
    q = s_ / 2 - 1.5
    return "".join(f'<rect x="{x+dx}" y="{y+dy}" width="{q}" height="{q}" fill="{c}"/>' for dx, dy, c in [(0, 0, "#F25022"), (q + 3, 0, "#7FBA00"), (0, q + 3, "#00A4EF"), (q + 3, q + 3, "#FFB900")])
ce = [("Microsoft Certified: Azure Data Scientist Associate (DP-100)", "Microsoft", "ms"), ("Oracle AI Vector Search Certified Professional", "Oracle", "or"),
      ("Microsoft Certified: Azure AI Fundamentals (AI-900)", "Microsoft", "ms"), ("NPTEL E-Business", "IIT Kharagpur", "np"), ("NPTEL Instruction for Good Learning", "IISc Bangalore", "np")]
H = 62 + len(ce) * 72 + 6
s = head(800, H, "CERTIFICATIONS", "Certifications: " + "; ".join(c[0] + ", " + c[1] for c in ce), "ce")
for i, (ti, iss, k) in enumerate(ce):
    y = 62 + i * 72
    s += f'<rect x="24" y="{y}" width="752" height="60" rx="10" fill="#0f0f0f" stroke="{S}" stroke-opacity=".18"/><rect x="24" y="{y+10}" width="3" height="40" fill="{R}"><animate attributeName="opacity" values="1;.3;1" dur="{3+i*.4}s" repeatCount="indefinite"/></rect>'
    if k == "ms": s += mslogo(42, y + 10, 40)
    elif k == "or": s += logo("oracle-original", 38, y + 6, 48, f"c{i}-")
    else: s += f'<rect x="38" y="{y+14}" width="52" height="32" rx="6" fill="none" stroke="{S}" stroke-opacity=".6"/><text x="64" y="{y+35}" text-anchor="middle" font-size="12" font-weight="800" letter-spacing="1" fill="{S}" {F}>NPTEL</text>'
    s += f'<text x="108" y="{y+27}" font-size="17" font-weight="600" fill="{S}" {F}>{ti}</text><text x="108" y="{y+48}" font-size="14" fill="{S}" fill-opacity=".65" {F}>{iss}</text>'
w("certifications.svg", s + "</svg>")

# ---------- learning ----------
le = [("Advanced MERN Stack Development", "Building"), ("Data Structures and Algorithms", "Practising"), ("Generative AI", "Exploring"), ("Retrieval-Augmented Generation", "Exploring"), ("System Design", "Studying"), ("Software Engineering", "Ongoing")]
H = 62 + 70 + 3 * 96 + 8
s = head(800, H, "CURRENTLY.LEARNING", "Currently learning: " + ", ".join(a for a, b in le), "le")
s += f'<text x="32" y="82" font-size="13" letter-spacing="3" fill="{S}" fill-opacity=".6" {F}>ALREADY USING</text>'
for j, c in enumerate(["MERN Stack", "Python", "Git &amp; GitHub"]):
    x = 196 + j * 150
    s += f'<rect x="{x}" y="64" width="136" height="30" rx="15" fill="#101010" stroke="{S}" stroke-opacity=".45"/><text x="{x+68}" y="84" text-anchor="middle" font-size="14" fill="{S}" {F}>{c}</text>'
s += f'<text x="32" y="126" font-size="13" letter-spacing="3" fill="{R}" {F}>LEARNING NOW</text><rect x="196" y="121" width="572" height="1" fill="{R}" fill-opacity=".4"/>'
for i, (t_, st) in enumerate(le):
    x = 24 + (i % 2) * 388; y = 140 + (i // 2) * 96
    s += f'<rect x="{x}" y="{y}" width="364" height="80" rx="10" fill="#101010" stroke="{S}" stroke-opacity=".3"/><rect x="{x}" y="{y+16}" width="3" height="48" fill="{R}"/><text x="{x+20}" y="{y+36}" font-size="17" font-weight="700" fill="{S}" {F}>{t_}</text><circle cx="{x+25}" cy="{y+57}" r="4.5" fill="{R}"><animate attributeName="opacity" values="1;.25;1" dur="{2+i*.3}s" repeatCount="indefinite"/></circle><text x="{x+38}" y="{y+62}" font-size="14" letter-spacing="3" fill="{R}" {F}>{st.upper()}</text>'
w("currently-learning.svg", s + "</svg>")

# ---------- connect buttons ----------
for nm, lab, art in [("linkedin", "LINKEDIN", lambda: logo("linkedin-original", 20, 14, 36, "li-")), ("github", "GITHUB", lambda: octocat(20, 14, 36, "gh"))]:
    w(f"connect-{nm}.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 70" role="img" aria-label="{lab.title()}"><title>{lab.title()}</title><defs><linearGradient id="rlB-{nm}" x1="0" x2="1"><stop offset="0" stop-color="{R}" stop-opacity="0"/><stop offset=".5" stop-color="{R}"/><stop offset="1" stop-color="{R}" stop-opacity="0"/></linearGradient></defs>
<rect x="1" y="1" width="238" height="68" rx="14" fill="{B}" stroke="{R}" stroke-opacity=".8" stroke-width="1.6"/><rect x="2" y="2" width="236" height="66" rx="13" fill="none" stroke="{S}" stroke-opacity=".25"/>
<rect x="14" y="66" width="90" height="2" fill="url(#rlB-{nm})"><animate attributeName="x" from="14" to="136" dur="3s" repeatCount="indefinite"/></rect>
{art()}<text x="68" y="41" font-size="17" font-weight="700" letter-spacing="4" fill="{S}" {F}>{lab}</text></svg>''')

# ---------- footer ----------
w("redline-footer.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 240" role="img" aria-label="Build Beyond Limits. Learn, Build, Innovate, Repeat. Samardeep Singh.">
<title>Build Beyond Limits. Learn, Build, Innovate, Repeat. Samardeep Singh.</title>
<defs><linearGradient id="rlF-metal" x1="0" x2="1" spreadMethod="reflect"><stop offset="0" stop-color="#8f8d8c"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="{S}"/><animateTransform attributeName="gradientTransform" type="translate" from="-1" to="1" dur="7s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="rlF-streak" x1="0" x2="1"><stop offset="0" stop-color="{R}" stop-opacity="0"/><stop offset=".5" stop-color="{R}"/><stop offset="1" stop-color="{R}" stop-opacity="0"/></linearGradient>
<radialGradient id="rlF-aura" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{R}" stop-opacity=".35"/><stop offset="1" stop-color="{R}" stop-opacity="0"/></radialGradient>
<filter id="rlF-glow" x="-20%" y="-300%" width="140%" height="700%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="rlF-grid" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="{S}" stroke-opacity=".05"/></pattern></defs>
<rect width="1000" height="240" rx="16" fill="{B}"/><rect width="1000" height="240" rx="16" fill="url(#rlF-grid)"/>
<ellipse cx="500" cy="120" rx="420" ry="110" fill="url(#rlF-aura)"><animate attributeName="opacity" values=".6;1;.6" dur="5s" repeatCount="indefinite"/></ellipse>
<rect x="60" y="34" width="880" height="2" fill="url(#rlF-streak)" opacity=".4"/>
<rect x="-240" y="33" width="240" height="4" rx="2" fill="url(#rlF-streak)" filter="url(#rlF-glow)"><animate attributeName="x" from="-240" to="1000" dur="5s" repeatCount="indefinite"/></rect>
<text x="500" y="110" text-anchor="middle" font-size="50" font-weight="900" letter-spacing="3" textLength="760" lengthAdjust="spacingAndGlyphs" fill="url(#rlF-metal)" {F}>BUILD BEYOND LIMITS.</text>
<text x="500" y="158" text-anchor="middle" font-size="20" letter-spacing="6" fill="{S}" {F}>Learn · Build · Innovate · Repeat</text>
<rect x="400" y="176" width="200" height="2" fill="{R}" filter="url(#rlF-glow)"><animate attributeName="opacity" values="1;.45;1" dur="3s" repeatCount="indefinite"/></rect>
<text x="500" y="212" text-anchor="middle" font-size="16" font-weight="700" letter-spacing="10" fill="{R}" {F}>SAMARDEEP SINGH</text>
<rect x="1" y="1" width="998" height="238" rx="15" fill="none" stroke="{S}" stroke-opacity=".35" stroke-width="1.5"/></svg>''')
print("assets built")
