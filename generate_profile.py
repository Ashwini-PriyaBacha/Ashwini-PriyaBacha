#!/usr/bin/env python3
# Generate Archive-style SVG profile cards for Ashwini-PriyaBacha.
# Python standard library only. Run: python generate_profile.py
# Optional: python generate_profile.py --skip-network

import argparse, json, math, urllib.request, urllib.error
from collections import Counter, defaultdict
from datetime import date, timedelta
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CARDS = ROOT / "cards"
USERNAME = "Ashwini-PriyaBacha"
LINKEDIN = "https://www.linkedin.com/in/ashwini-priya-013868431"
LEETCODE = "https://leetcode.com/u/wFt7jnH3AI/"
EMAIL = "mailto:ashwinibacha12@gmail.com"

PROJECTS = [
    ("THREADS", "AI / RAG / FASHION & CULTURAL INTELLIGENCE", "IN PROGRESS", "#57472f", "flower",
     "https://github.com/Ashwini-PriyaBacha/THREADS"),
    ("GPT_FROM_SCRATCH", "PYTORCH / TRANSFORMERS / NLP", "COMPLETED", "#806b46", "vortex",
     "https://github.com/Ashwini-PriyaBacha/GPT_FROM_SCRATCH"),
    ("NEURAL NETWORK", "PYTHON / NUMPY / DEEP LEARNING", "COMPLETED", "#a0845a", "network",
     "https://github.com/Ashwini-PriyaBacha/Neural-Network-From-Scratch"),
]

ARCHIVE_OVERLAY = '''
<defs>
 <radialGradient id="archive-wash"><stop offset="0" stop-color="#c4ad79" stop-opacity=".14"/><stop offset=".72" stop-color="#c4ad79" stop-opacity=".07"/><stop offset="1" stop-color="#c4ad79" stop-opacity="0"/></radialGradient>
 <radialGradient id="archive-edge-fade"><stop offset="0" stop-color="white"/><stop offset=".68" stop-color="white" stop-opacity=".8"/><stop offset="1" stop-color="white" stop-opacity="0"/></radialGradient>
 <mask id="archive-fade-mask"><rect width="{w}" height="{h}" fill="url(#archive-edge-fade)"/></mask>
 <linearGradient id="archive-prism"><stop stop-color="#9a8160" stop-opacity="0"/><stop offset=".5" stop-color="#c4ad79" stop-opacity=".5"/><stop offset="1" stop-color="#9a8160" stop-opacity="0"/></linearGradient>
 <pattern id="archive-scanlines" width="4" height="8" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#756448" opacity=".12"/></pattern>
 <pattern id="archive-dust" width="91" height="73" patternUnits="userSpaceOnUse"><circle cx="7" cy="12" r=".8" fill="#756448" opacity=".24"/><circle cx="35" cy="48" r=".6" fill="#756448" opacity=".18"/><circle cx="72" cy="21" r=".7" fill="#756448" opacity=".22"/><circle cx="58" cy="64" r=".5" fill="#756448" opacity=".16"/><circle cx="86" cy="53" r=".7" fill="#756448" opacity=".18"/></pattern>
 <style>@media (prefers-reduced-motion: reduce){{.archive-sweep{{display:none!important}}}}</style>
</defs>
<rect width="{w}" height="{h}" fill="url(#archive-wash)" mask="url(#archive-fade-mask)" pointer-events="none"/>
<rect width="{w}" height="{h}" fill="url(#archive-scanlines)" mask="url(#archive-fade-mask)" opacity=".42" pointer-events="none"/>
<rect width="{w}" height="{h}" fill="url(#archive-dust)" mask="url(#archive-fade-mask)" opacity=".5" pointer-events="none"/>
<rect class="archive-sweep" x="0" y="-2" width="{w}" height="2" fill="url(#archive-prism)" mask="url(#archive-fade-mask)" opacity=".35" pointer-events="none">
 <animate attributeName="y" from="-2" to="{h}" dur="12s" repeatCount="indefinite"/>
</rect>
'''

def finish_svg(source):
    """Add the shared Archive film finish and a quiet repeating scan pass."""
    if 'id="archive-fade-mask"' in source:
        return source
    import re
    match = re.search(r'<svg[^>]*width="(\d+)"[^>]*height="(\d+)"', source)
    if not match or '</svg>' not in source:
        return source
    w, h = map(int, match.groups())
    viewbox = re.search(r'viewBox="[\d.]+\s+([\d.]+)\s+[\d.]+\s+[\d.]+"', source)
    y_offset = float(viewbox.group(1)) if viewbox else 0
    overlay = ARCHIVE_OVERLAY.format(w=w, h=h, w2=max(0, w-2), h2=max(0, h-2))
    if y_offset:
        overlay = f'<g transform="translate(0 {y_offset})">{overlay}</g>'
    return source.replace('</svg>', overlay + '</svg>')

def ascii_art(name, title, crop):
    """Use asciify-engine-generated SVG art, with a landscape crop for the README."""
    path = CARDS / name
    source = path.read_text(encoding="utf-8")
    import re
    if 'id="archive-fade-mask"' in source:
        source = re.sub(r'<title>.*?</title>', f'<title>{escape(title)}</title>', source, count=1)
        path.write_text(source, encoding="utf-8")
        return
    w, h = map(int, re.search(r'<svg[^>]*width="(\d+)"[^>]*height="(\d+)"', source).groups())
    y, crop_h = crop
    crop_h = min(crop_h, h-y)
    source = re.sub(r'<svg([^>]*)>', lambda m: re.sub(r'viewBox="[^"]+"', f'viewBox="0 {y} {w} {crop_h}"', re.sub(r'height="\d+"', f'height="{crop_h}"', m.group(0))), source, count=1)
    source = re.sub(r'<title>.*?</title>', f'<title>{escape(title)}</title>', source, count=1)
    path.write_text(finish_svg(source), encoding="utf-8")

def archive_motion(svg_text):
    return finish_svg(svg_text)

def archive_activity(source):
    """Keep current contribution values while removing the old dark panel."""
    import re
    if 'id="archive-fade-mask"' in source:
        return source
    marker = '<defs>\n <radialGradient id="archive-vignette">'
    if marker in source:
        source = source.split(marker, 1)[0] + '</svg>'
    source = re.sub(r'<rect x="1" y="1" width="1198" height="298"[^>]*/>', '', source)
    source = re.sub(r'<path d="M22 48 H1178"[^>]*/>', '<path d="M22 48 H1178" stroke="url(#aurora)" stroke-opacity=".48"/>', source)
    source = re.sub(r'<linearGradient id="aurora".*?</linearGradient>', '<linearGradient id="aurora"><stop offset="0" stop-color="#57472f"/><stop offset=".5" stop-color="#8f7753"/><stop offset="1" stop-color="#c4ad79"/></linearGradient>', source, flags=re.S)
    for old, new in {
        "#8FA0B5":"#57472f", "#F4F6FA":"#352d22", "#91A0B2":"#756448", "#A8B4C4":"#756448",
        "#070B12":"none", "#263243":"#8f7753", "#6FE8F4":"#57472f", "#B79BFF":"#8f7753",
        "#FF9FCB":"#a7867b", "#FFC48B":"#c4ad79", "#9AF7F0":"#8f7753", "#B9A2FF":"#9f8c6c",
        "#FFB7D8":"#806f61", "#7BEAF2":"#766b58", "#05070B":"#ffffff",
    }.items():
        source = source.replace(old, new)
    return finish_svg(source)

def svg(width, height, body, extra_defs=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">
<title>Ashwini Priya — GitHub profile card</title>
<defs>
 <linearGradient id="aurora" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#57472f"/><stop offset=".38" stop-color="#8f7753"/>
  <stop offset=".7" stop-color="#a7867b"/><stop offset="1" stop-color="#c4ad79"/>
 </linearGradient>
 <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#8f7753" stop-opacity=".18"/>
  <stop offset=".5" stop-color="#9f8c6c" stop-opacity=".12"/>
  <stop offset="1" stop-color="#806f61" stop-opacity=".04"/>
 </linearGradient>
 <radialGradient id="glow"><stop offset="0" stop-color="#b9a77f" stop-opacity=".22"/>
  <stop offset=".55" stop-color="#766b58" stop-opacity=".08"/><stop offset="1" stop-color="#090806" stop-opacity="0"/></radialGradient>
 <filter id="blur"><feGaussianBlur stdDeviation="12"/></filter>
 <filter id="soft"><feGaussianBlur stdDeviation="3"/></filter>
 <filter id="shadow"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 {extra_defs}
</defs>{body}{ARCHIVE_OVERLAY.format(w=width, h=height, w2=width-2, h2=height-2)}</svg>'''

def panel(w, h, label):
    return f'''<path d="M22 48 H{w-22}" stroke="url(#aurora)" stroke-opacity=".48"/>
<text x="28" y="31" fill="#57472f" font-size="10" letter-spacing="3" font-family="monospace">{escape(label.upper())}</text>'''

def particle_field(seed, count, w, h):
    out, x = [], seed
    for _ in range(count):
        x = (x * 1103515245 + 12345) & 0x7fffffff
        px = 10 + x % (w-20)
        x = (x * 1103515245 + 12345) & 0x7fffffff
        py = 10 + x % (h-20)
        radius = .5 + (x >> 8) % 12 / 10
        out.append(f'<circle cx="{px}" cy="{py}" r="{radius:.1f}" fill="#DDFBFF" opacity=".48"/>')
    return "".join(out)

def hero():
    w, h = 1200, 430
    b = panel(w, h, "COMPUTATIONAL FIELD NOTES") + particle_field(17, 95, w, h)
    b += '<ellipse cx="900" cy="218" rx="270" ry="185" fill="url(#glow)" filter="url(#blur)"/>'
    b += '<g fill="none" stroke-linecap="round" filter="url(#shadow)">'
    for i in range(16):
        ry, rx = 35+i*8, 75+i*10
        b += f'<path d="M {900-rx} 218 C {900-rx*.55} {218-ry*1.8}, {900+rx*.35} {218-ry*1.7}, {900+rx} 218 C {900+rx*.45} {218+ry*1.45}, {900-rx*.35} {218+ry*1.6}, {900-rx} 218" stroke="url(#aurora)" stroke-width="1.5" opacity=".48"/>'
    b += '</g><ellipse cx="900" cy="218" rx="72" ry="56" fill="none" stroke="url(#aurora)" stroke-width="2"/>'
    b += '<ellipse cx="900" cy="218" rx="104" ry="74" fill="none" stroke="#8f7753" stroke-width="3" opacity=".4" filter="url(#soft)"/>'
    code = ["class Attention(nn.Module):", "def forward(self, tokens):", "embeddings = self.encode(tokens)",
            "context = self.attend(embeddings)", "return self.project(context)", "for layer in transformer:",
            "    hidden = layer(hidden)", "loss.backward()", "optimizer.step()", "vector_store.search(query)",
            "retrieved = rerank(results)", "response = generate(context)"]
    for i, line in enumerate(code):
        b += f'<text x="{1035-i*5}" y="{104+i*22}" fill="#57472f" opacity=".72" font-size="11" font-family="monospace">{escape(line)}</text>'
    b += '''<text x="48" y="125" fill="#352d22" font-size="43" font-weight="700" font-family="Arial">Ashwini Priya</text>
<text x="50" y="160" fill="#c4ad79" font-size="14" letter-spacing="2" font-family="monospace">AI / SOFTWARE / RESEARCH</text>
<text x="50" y="215" fill="#514737" font-size="15" font-family="Arial">
<tspan x="50">Computer Science undergraduate exploring AI/ML, software engineering,</tspan>
<tspan x="50" dy="24">and the ideas behind intelligent systems. Interested in building</tspan>
<tspan x="50" dy="24">thoughtful technology through experimentation, research, and design.</tspan></text>
<text x="50" y="345" fill="#756448" font-size="10" letter-spacing="2" font-family="monospace">CURIOUS BY DESIGN · BUILDING WITH INTENT</text>
<path d="M50 365 H430" stroke="url(#aurora)" stroke-width="2"/>
<text x="50" y="395" fill="#756448" font-size="10" letter-spacing="2" font-family="monospace">COMPUTER SCIENCE UNDERGRADUATE</text>'''
    return svg(w, h, b, '''<style>@keyframes pulse{0%,100%{opacity:.5}50%{opacity:.95}} ellipse{animation:pulse 6s ease-in-out infinite}</style>''')

def flower(cx, cy, scale):
    b = [f'<g transform="translate({cx} {cy}) scale({scale})" filter="url(#shadow)">']
    for i in range(9):
        b.append(f'<ellipse transform="rotate({i*40})" cx="0" cy="-38" rx="18" ry="47" fill="url(#glass)" stroke="url(#aurora)" stroke-width="1.4" opacity=".82"/>')
    b += ['<circle r="15" fill="#8f7753" opacity=".58"/>', '</g>']
    return "".join(b)

def projects():
    w, h = 1200, 270
    b = panel(w, h, "SELECTED WORK / THREE FEATURED BUILDS")
    for i, (name, sub, status, accent, kind, url) in enumerate(PROJECTS):
        x = 18+i*394
        b += f'<path d="M{x+20} 230 H{x+354}" stroke="url(#aurora)" stroke-opacity=".35"/>'
        b += f'<circle cx="{x+310}" cy="145" r="65" fill="url(#glow)" opacity=".6"/>'
        if kind == "flower":
            b += flower(x+310, 145, .72)
        elif kind == "vortex":
            b += f'<ellipse cx="{x+310}" cy="145" rx="48" ry="20" fill="none" stroke="url(#aurora)" stroke-width="3" transform="rotate(-25 {x+310} 145)"/>'
            b += f'<ellipse cx="{x+310}" cy="145" rx="25" ry="11" fill="none" stroke="{accent}"/>'
        else:
            for j in range(4):
                b += f'<circle cx="{x+276+j*22}" cy="{112+(j%2)*30}" r="7" fill="{accent}"/>'
            b += f'<path d="M{x+276} 112 L{x+298} 142 L{x+320} 112 L{x+342} 142" stroke="url(#aurora)" stroke-width="2" fill="none"/>'
        b += f'<text x="{x+22}" y="105" fill="#352d22" font-size="16" font-weight="700" font-family="monospace">{escape(name)}</text>'
        b += f'<text x="{x+22}" y="133" fill="#756448" font-size="9" letter-spacing="1" font-family="monospace">{escape(sub)}</text>'
        b += f'<text x="{x+22}" y="207" fill="{accent}" font-size="10" letter-spacing="2" font-family="Arial">{status}</text>'
    return svg(w, h, b, '''<style>@keyframes glint{0%,100%{opacity:.4}50%{opacity:.9}} rect{animation:glint 8s ease-in-out infinite}</style>''')

def individual_project_card(index):
    name, sub, status, accent, kind, url = PROJECTS[index]
    w, h = 390, 220
    b = panel(w, h, "PROJECT / " + str(index+1).zfill(2))
    b += f'<circle cx="315" cy="135" r="75" fill="url(#glow)" opacity=".65"/>'
    if kind == "flower":
        b += flower(315, 132, .62)
    elif kind == "vortex":
        b += '<ellipse cx="315" cy="132" rx="55" ry="23" fill="none" stroke="url(#aurora)" stroke-width="3" transform="rotate(-25 315 132)"/>'
        b += f'<ellipse cx="315" cy="132" rx="26" ry="12" fill="none" stroke="{accent}"/>'
    else:
        for j in range(4):
            b += f'<circle cx="{275+j*24}" cy="{108+(j%2)*34}" r="8" fill="{accent}"/>'
        b += '<path d="M275 108 L299 142 L323 108 L347 142" stroke="url(#aurora)" stroke-width="2" fill="none"/>'
    b += f'<text x="24" y="91" fill="#352d22" font-size="16" font-weight="700" font-family="monospace">{escape(name)}</text>'
    b += f'<text x="24" y="120" fill="#756448" font-size="9" letter-spacing="1" font-family="monospace">{escape(sub)}</text>'
    b += f'<text x="24" y="190" fill="{accent}" font-size="10" letter-spacing="2" font-family="Arial">{status}</text>'
    return svg(w, h, b)

def skills():
    w, h = 1200, 330
    b = panel(w, h, "TOOLS / METHODS / PRACTICE")
    groups = [
        ("PROGRAMMING", ["Python","C","Java","SQL"]),
        ("AI / MACHINE LEARNING", ["NumPy","PyTorch","Scikit-learn"]),
        ("GENERATIVE AI", ["RAG","LangChain","Transformers"]),
        ("WEB DEVELOPMENT", ["HTML","CSS","Django"]),
        ("DATA & VISUALIZATION", ["Pandas","Matplotlib","Streamlit"]),
        ("DESIGN", ["Figma","Canva","UI/UX"]),
    ]
    for i,(heading,tags) in enumerate(groups):
        x, y = 28+(i%3)*390, 88+(i//3)*112
        b += f'<text x="{x}" y="{y}" fill="#806b46" font-size="11" letter-spacing="2" font-family="monospace">{escape(heading)}</text>'
        for j,tag in enumerate(tags):
            tx, ty = x+(j%3)*112, y+28+(j//3)*32
            b += f'<text x="{tx+51}" y="{ty+2}" fill="#514737" text-anchor="middle" font-size="11" font-family="monospace">{escape(tag)}</text>'
    b += '<text x="28" y="302" fill="#756448" font-size="10" letter-spacing="1.5" font-family="monospace">CURRENT WORKING KNOWLEDGE AND PROJECT EXPERIENCE</text>'
    return svg(w, h, b)

def fetch_contributions():
    url = f"https://github-contributions-api.jogruber.de/v4/{USERNAME}?y=last"
    req = urllib.request.Request(url, headers={"User-Agent":"profile-card-generator/1.0"})
    with urllib.request.urlopen(req, timeout=12) as response:
        payload = json.loads(response.read().decode("utf-8"))
    return [{"date":date.fromisoformat(r["date"]), "count":int(r.get("count",0))}
            for r in payload.get("contributions",[]) if r.get("date")]

def activity_metrics(rows):
    if not rows: return {}
    counts = {r["date"]:r["count"] for r in rows}
    active = [r for r in rows if r["count"]>0]
    today = date.today()
    cursor = today if counts.get(today,0)>0 else today-timedelta(days=1)
    streak = 0
    while counts.get(cursor,0)>0:
        streak += 1
        cursor -= timedelta(days=1)
    weekdays, months = Counter(), defaultdict(int)
    for r in rows:
        weekdays[r["date"].strftime("%A")] += r["count"]
        months[r["date"].strftime("%b")] += r["count"]
    return {"total":sum(counts.values()), "active":len(active), "streak":streak,
            "busiest":weekdays.most_common(1)[0][0], "months":dict(months)}

def activity(metrics):
    w,h = 1200,300
    b = panel(w,h,"CONTRIBUTION SIGNAL / LAST 12 MONTHS")
    if not metrics:
        b += '''<text x="35" y="115" fill="#352d22" font-size="22" font-family="Arial">Contribution data unavailable</text>
<text x="35" y="150" fill="#756448" font-size="13" font-family="Arial">Re-run this script with internet access to fetch public GitHub activity.</text>
<text x="35" y="185" fill="#756448" font-size="13" font-family="Arial">No totals or streaks have been estimated.</text>'''
        return svg(w,h,b)
    values = [(str(metrics["total"]), "CONTRIBUTIONS"), (str(metrics["active"]), "ACTIVE DAYS"),
              (str(metrics["streak"]), "CURRENT STREAK (DAYS)"), (metrics["busiest"].upper(), "BUSIEST WEEKDAY")]
    for i,(value,label) in enumerate(values):
        x = 35+i*285
        b += f'<text x="{x}" y="103" fill="#352d22" font-size="29" font-family="Arial" font-weight="700">{escape(value)}</text>'
        b += f'<text x="{x}" y="125" fill="#756448" font-size="10" letter-spacing="2" font-family="monospace">{label}</text>'
    month_order = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    maxv = max(metrics["months"].values()) or 1
    for i,m in enumerate(month_order):
        x, val = 36+i*94, metrics["months"].get(m,0)
        bh = 85*val/maxv
        b += f'<rect x="{x}" y="{242-bh:.1f}" width="44" height="{bh:.1f}" rx="5" fill="url(#aurora)" opacity=".82"/>'
        b += f'<text x="{x+22}" y="264" fill="#756448" font-size="10" text-anchor="middle" font-family="monospace">{m}</text>'
    return svg(w,h,b)

def research():
    w,h=1200,220
    b=panel(w,h,"RESEARCH / IN PROGRESS")
    b += '<circle cx="1040" cy="150" r="78" fill="url(#glow)"/>'
    nodes=[(980,110),(1040,90),(1100,120),(1010,165),(1070,180),(1140,165)]
    for a,c in [(0,1),(1,2),(0,3),(1,3),(1,4),(2,4),(2,5),(3,4),(4,5)]:
        b += f'<path d="M{nodes[a][0]} {nodes[a][1]} L{nodes[c][0]} {nodes[c][1]}" stroke="url(#aurora)" opacity=".7"/>'
    for x,y in nodes: b += f'<circle cx="{x}" cy="{y}" r="6" fill="#c4ad79" filter="url(#soft)"/>'
    b += '''<text x="30" y="94" fill="#352d22" font-size="20" font-weight="700" font-family="monospace">Cross-Silo Federated Learning for Intrusion Detection</text>
<text x="30" y="123" fill="#756448" font-size="12" font-family="Arial">A comparative study against centralized baselines</text>
<text x="30" y="166" fill="#c4ad79" font-size="10" letter-spacing="2" font-family="monospace">FEDERATED LEARNING · PRIVACY · NETWORK SECURITY</text>
<text x="30" y="190" fill="#756448" font-size="10" font-family="monospace">Secure Aggregation / Differential Privacy / Homomorphic Encryption</text>'''
    return svg(w,h,b)

def socials():
    w,h=1200,145
    b=panel(w,h,"FIND ME / CONNECT")
    for i,(label,value) in enumerate([("LINKEDIN",LINKEDIN),("LEETCODE",LEETCODE),("EMAIL","ashwinibacha12@gmail.com")]):
        x=35+i*390
        b += f'<text x="{x}" y="91" fill="#c4ad79" font-size="11" letter-spacing="2" font-family="monospace">{label}</text>'
        b += f'<text x="{x}" y="116" fill="#514737" font-size="13" font-family="monospace">{escape(value)}</text>'
    return svg(w,h,b)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--skip-network",action="store_true")
    args=parser.parse_args()
    CARDS.mkdir(parents=True,exist_ok=True)
    metrics={}
    if not args.skip_network:
        try:
            metrics=activity_metrics(fetch_contributions())
            print("Fetched public GitHub contribution data.")
        except Exception as exc:
            print("Contribution API unavailable:",exc)
            print("Activity card will show unavailable-data text; no values are invented.")
    activity_card = activity(metrics)
    if not metrics and (CARDS / "activity.svg").exists():
        activity_card = archive_activity((CARDS / "activity.svg").read_text(encoding="utf-8"))
        print("Kept the existing contribution figures (no fresh data was available).")
    outputs={"hero.svg":hero(),"projects.svg":projects(),"project_threads.svg":individual_project_card(0),"project_gpt.svg":individual_project_card(1),"project_neural_network.svg":individual_project_card(2),"skills.svg":skills(),
             "activity.svg":activity_card,"research.svg":research(),"socials.svg":socials()}
    for name,content in outputs.items():
        (CARDS/name).write_text(content,encoding="utf-8")
        print("Created cards/"+name)
    for name, title, crop in [
        ("archive_about.svg", "Archive portrait — About Ashwini Priya", (170, 420)),
        ("archive_skills.svg", "Archive phone collage — Skills", (150, 390)),
        ("archive_research.svg", "Archive code vortex — Research", (190, 390)),
        ("archive_threads.svg", "Archive portal landscape — THREADS", (150, 350)),
    ]:
        if (CARDS / name).exists():
            ascii_art(name, title, crop)
            print("Prepared cards/"+name)
    readme=f'''<!-- Generated by generate_profile.py. Run with --skip-network to keep the current contribution figures. -->

<div align="center">

### ASHWINI PRIYA · PROFILE ARCHIVE / 001

`COMPUTER SCIENCE` · `AI / MACHINE LEARNING` · `SOFTWARE / RESEARCH`

</div>

I’m a Computer Science undergraduate exploring AI/ML, software engineering, and intelligent systems. I like learning by building, experimenting, and turning ideas into thoughtful, useful technology.

### `01 / ABOUT`

Current focus: practical AI, software development, and research. I’m interested in how systems work and how careful design can make them easier to use.

<p align="center"><img src="cards/archive_about.svg" alt="Archive-style ASCII portrait in warm sepia characters" width="100%"></p>

### `02 / PROJECT INDEX`

Selected work across retrieval-augmented generation, language models, and neural networks.

<p align="center">
  <a href="https://github.com/Ashwini-PriyaBacha/THREADS"><img src="cards/project_threads.svg" alt="THREADS — AI, RAG, fashion and cultural intelligence; in progress" width="32.5%"></a>
  <a href="https://github.com/Ashwini-PriyaBacha/GPT_FROM_SCRATCH"><img src="cards/project_gpt.svg" alt="GPT from scratch" width="32.5%"></a>
  <a href="https://github.com/Ashwini-PriyaBacha/Neural-Network-From-Scratch"><img src="cards/project_neural_network.svg" alt="Neural network from scratch" width="32.5%"></a>
</p>

**THREADS** — a work in progress exploring AI, RAG, fashion, and cultural intelligence.  
**GPT_FROM_SCRATCH** — a completed PyTorch, Transformers, and NLP build.  
**NEURAL NETWORK** — a completed Python and NumPy deep learning implementation.

<p align="center"><img src="cards/archive_threads.svg" alt="Portal landscape rendered as sepia ASCII art" width="100%"></p>

### `03 / SKILL INDEX`

<p align="center">
  <img src="cards/skills.svg" alt="Skills across programming, AI, generative AI, web, data, and design" width="100%">
</p>

Programming: Python, C, Java, SQL · AI/ML: NumPy, PyTorch, Scikit-learn · Generative AI: RAG, LangChain, Transformers · Web: HTML, CSS, Django · Data: Pandas, Matplotlib, Streamlit · Design: Figma, Canva, UI/UX

<p align="center"><img src="cards/archive_skills.svg" alt="Vintage mobile devices rendered as Archive-style ASCII art" width="100%"></p>

### `04 / RESEARCH NOTES`

**Cross-Silo Federated Learning for Intrusion Detection** — a comparative study against centralized baselines, focused on federated learning, privacy, and network security. Topics include Secure Aggregation, Differential Privacy, and Homomorphic Encryption.

<p align="center"><img src="cards/research.svg" alt="Research card: Cross-Silo Federated Learning for Intrusion Detection" width="100%"></p>
<p align="center"><img src="cards/archive_research.svg" alt="Code vortex rendered as Archive-style ASCII art" width="100%"></p>

### `05 / CONTRIBUTION RECORD`

Public GitHub contribution activity for the last 12 months. Run the generator with network access to refresh these figures.

<p align="center">
  <img src="cards/activity.svg" alt="GitHub contribution activity for the last 12 months" width="100%">
</p>

### `06 / OPEN CHANNELS`

<p align="center">
  <a href="{LINKEDIN}">LinkedIn</a> ·
  <a href="{LEETCODE}">LeetCode</a> ·
  <a href="{EMAIL}">Email</a>
</p>

<p align="center"><img src="cards/socials.svg" alt="Contact links" width="100%"></p>

<div align="center">`ARCHIVE STATUS: OPEN` · `RECORD 001 / ONGOING WORK`</div>
'''
    (ROOT/"README.md").write_text(readme,encoding="utf-8")
    print("Created README.md")

if __name__=="__main__":
    main()
