#!/usr/bin/env python3
"""Build the profile README's collector-card SVGs from public contribution data."""

import argparse
import json
import textwrap
import urllib.request
from datetime import date, timedelta
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CARDS = ROOT / "cards"
USERNAME = "Ashwini-PriyaBacha"
PROFILE = f"https://github.com/{USERNAME}"
PROJECTS = [
    ("GPT_FROM_SCRATCH", "A character-level GPT built from scratch in PyTorch, with an interactive Shakespeare text generator.", "PYTHON · PYTORCH · TRANSFORMERS", "https://github.com/Ashwini-PriyaBacha/GPT_FROM_SCRATCH", "01", "BUILD COMPLETE"),
    ("Neural-Network-From-Scratch", "A NumPy neural network trained on MNIST handwritten digits.", "PYTHON · NUMPY · DEEP LEARNING", "https://github.com/Ashwini-PriyaBacha/Neural-Network-From-Scratch", "02", "BUILD COMPLETE"),
    ("GoogleCTF", "A beginner CTF exercise using Netcat and Python automation to solve a password challenge.", "PYTHON · CYBERSECURITY · CTF", "https://github.com/Ashwini-PriyaBacha/GoogleCTF", "03", "IN PROGRESS"),
    ("Steganography_Project", "Hide encrypted text in ordinary writing with invisible Unicode characters and AES.", "PYTHON · AES · STEGANOGRAPHY", "https://github.com/Ashwini-PriyaBacha/Steganography_Project", "04", "IN PROGRESS"),
]

DEFS = '''<defs>
 <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#5b6be8"/><stop offset=".48" stop-color="#23d7b0"/><stop offset=".78" stop-color="#27cda0"/><stop offset="1" stop-color="#d07caa"/></linearGradient>
 <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#23d7b0" stop-opacity="0"/><stop offset=".5" stop-color="#23d7b0" stop-opacity=".35"/><stop offset="1" stop-color="#23d7b0" stop-opacity="0"/></linearGradient>
 <pattern id="lines" width="4" height="6" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#c9fff0" opacity=".035"/></pattern>
 <radialGradient id="shade"><stop offset=".57" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></radialGradient>
 <style>@media(prefers-reduced-motion:reduce){.sweep{display:none}} .sweep{animation:scan 10s linear infinite}@keyframes scan{from{transform:translateY(-300px)}to{transform:translateY(500px)}}</style>
</defs>'''

def wrap_svg(w, h, body, title="Ashwini Priya Bacha profile card"):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title">
<title id="title">{escape(title)}</title>{DEFS}<rect width="{w}" height="{h}" rx="26" fill="#0b1916"/>{body}
<rect width="{w}" height="{h}" rx="26" fill="url(#lines)"/><rect width="{w}" height="{h}" rx="26" fill="url(#shade)"/><rect class="sweep" x="0" y="0" width="{w}" height="2" fill="url(#shine)"/><rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="24" fill="none" stroke="url(#edge)" stroke-width="3"/>
</svg>'''

def txt(x, y, value, size=18, color="#d8eee7", weight=500, spacing=0):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="Verdana,Arial,sans-serif" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}">{escape(str(value))}</text>'

def logo(x, y, s=1):
    # A small, crisp pixel sigil in the same visual language as the reference.
    cells = [(0,0),(1,0),(3,0),(4,0),(0,1),(1,1),(3,1),(4,1),(2,2),(0,3),(1,3),(3,3),(4,3),(0,4),(1,4),(3,4),(4,4)]
    out = [f'<rect x="{x}" y="{y}" width="{140*s}" height="{140*s}" rx="20" fill="#162f2a" stroke="url(#edge)" stroke-width="3"/>']
    cell = 18*s
    for cx, cy in cells:
        out.append(f'<rect x="{x+18*s+cx*cell}" y="{y+18*s+cy*cell}" width="{cell}" height="{cell}" fill="#7bd8bd" opacity="{.85 if (cx+cy)%2 else .66}"/>')
    return ''.join(out)

def make_hero(stats, streak):
    body = [logo(54, 46, 1.35), txt(56, 258, "COMMON · 28 REPOS · SINCE 2024", 12, "#8ba8a1", 600, 2)]
    body += [txt(475, 75, "COLLECTOR'S EDITION  ·  2026", 13, "#54d7c1", 700, 2),
             txt(475, 133, "@ashwini-priyabacha", 36, "#e0f3ec", 700),
             txt(475, 164, "Python · HTML developer", 17, "#9bb5ad", 500)]
    tiles = [(475,190,"★",stats.get("stars",2),"STARS"),(720,190,"◉",stats.get("followers",0),"FOLLOWERS"),(475,268,"⌁",stats.get("contributions",67),"CONTRIBUTIONS"),(720,268,"↗",streak,"DAY STREAK")]
    for x,y,icon,val,label in tiles:
        body.append(f'<rect x="{x}" y="{y}" width="220" height="62" rx="16" fill="#10241f" stroke="#24443c"/>')
        body += [txt(x+17,y+28,val,25,"#34d9b2",700),txt(x+18,y+48,label,9,"#91aaa3",700,1.5)]
    return wrap_svg(1000,360,''.join(body),"Collector's edition profile header for Ashwini Priya Bacha")

def make_collector():
    body = [txt(42,46,"COLLECTOR CARD",12,"#52d8c2",700,2), txt(42,96,"ashwini-priyabacha",30,"#e1f4ee",700),
            txt(42,132,"Python developer. Exploring AI/ML, software, and intelligent systems.",17,"#a9c1b9"),
            txt(42,165,"Currently building from fundamentals: language models · neural networks · secure text",13,"#799990"),
            txt(42,204,"●  4 FEATURED PROJECTS     ◆  PYTHON / AI     ◇  RESEARCH & EXPERIMENTS",11,"#73ada0",700,1)]
    body.append(logo(790,36,1.15))
    return wrap_svg(1000,238,''.join(body),"Collector card and profile introduction")

def make_project(project):
    name, desc, stack, url, number, status = project
    body = [txt(32,39,f"CARD {number}   /   {status}",11,"#57d9c2",700,1.6),
            txt(32,80,name,21,"#def2eb",700)]
    for i,line in enumerate(textwrap.wrap(desc,width=54)):
        body.append(txt(32,111+i*18,line,12,"#9fb7af"))
    body += [txt(32,159,stack,10,"#6cae9f",700,1.3),
            txt(32,185,"↗  OPEN PROJECT",10,"#4ce0ba",700,1.3)]
    return wrap_svg(480,210,''.join(body),f"{name}: {desc}")

def make_skills():
    groups = [
        ("PROGRAMMING", "Python   ·   C   ·   Java   ·   SQL"),
        ("AI / MACHINE LEARNING", "NumPy   ·   PyTorch   ·   Scikit-learn"),
        ("GENERATIVE AI", "RAG   ·   LangChain   ·   Transformers"),
        ("WEB DEVELOPMENT", "HTML   ·   CSS   ·   Django"),
        ("DATA & VISUALIZATION", "Pandas   ·   Matplotlib   ·   Streamlit"),
        ("DESIGN", "Figma   ·   Canva   ·   UI/UX"),
    ]
    body=[txt(36,44,"POWERS  /  TOOLS & PRACTICE",12,"#55d8c1",700,2)]
    for i,(head,items) in enumerate(groups):
        col=i%2; row=i//2; x=38+col*480; y=84+row*88
        body += [txt(x,y,head,12,"#72ddc7",700,1.4),txt(x,y+29,items,15,"#d1e6df",500)]
        body.append(f'<path d="M{x} {y+46}h410" stroke="#203d36" stroke-width="3"/><path d="M{x} {y+46}h{120+(i*37)%220}" stroke="url(#edge)" stroke-width="3" opacity=".72"/>')
    body.append(txt(38,351,"CURRENT WORKING KNOWLEDGE · PROJECT EXPERIENCE · ALWAYS LEARNING",10,"#829c94",600,1.5))
    return wrap_svg(1000,390,''.join(body),"Skills and tools")

def make_research():
    body=[txt(38,43,"RESEARCH FILE  /  001",12,"#54d8c0",700,2),
          txt(38,91,"Cross-Silo Federated Learning",25,"#e0f3ec",700),
          txt(38,123,"for Intrusion Detection",25,"#e0f3ec",700),
          txt(38,160,"Comparative study against centralized baselines",14,"#9fb7af"),
          txt(38,194,"SECURE AGGREGATION   ·   DIFFERENTIAL PRIVACY   ·   HOMOMORPHIC ENCRYPTION",10,"#67b6a5",700,1)]
    # A small network motif gives the research section its own visual anchor.
    nodes=[(790,84),(866,60),(930,108),(836,151),(920,174),(764,169)]
    links=[(0,1),(1,2),(0,3),(3,4),(4,2),(5,3),(5,0),(3,2)]
    for a,b in links:
        x1,y1=nodes[a]; x2,y2=nodes[b]
        body.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="url(#edge)" opacity=".5" stroke-width="2"/>')
    for i,(x,y) in enumerate(nodes):
        body.append(f'<circle cx="{x}" cy="{y}" r="{7 if i==0 else 5}" fill="#35d9b0" opacity=".9"/>')
    return wrap_svg(1000,230,''.join(body),"Federated learning intrusion detection research")

def make_activity(data):
    by_date={item["date"]:item for item in data.get("contributions",[])}
    end=date.today()
    # Start on the Sunday 25 weeks before the current week so today's square
    # remains visible and future dates stay empty, as on GitHub's own grid.
    start=end-timedelta(days=((end.weekday()+1)%7)+175)
    days=[start+timedelta(days=i) for i in range(182)]
    counts=[by_date.get(day.isoformat(),{}).get("count",0) for day in days]
    # Keep columns aligned to Sunday, as in GitHub's contribution calendar.
    while days[0].weekday()!=6:
        days.insert(0,days[0]-timedelta(days=1)); counts.insert(0,0)
    rows=[]
    palette=["#18302b","#245047","#277864","#28a486","#32d7ae"]
    for i,day in enumerate(days):
        col=i//7; row=(day.weekday()+1)%7
        count=by_date.get(day.isoformat(),{}).get("count",0) if day<=end else 0
        level=0 if count==0 else min(4,1+(count>=2)+(count>=4)+(count>=7))
        x=40+col*15; y=99+row*15
        rows.append(f'<rect x="{x}" y="{y}" width="10" height="10" rx="2" fill="{palette[level]}"/>')
    streak=0
    d=end
    while by_date.get(d.isoformat(),{}).get("count",0)>0:
        streak+=1; d-=timedelta(days=1)
    total=data.get("total",{}).get("lastYear",sum(by_date.get(day.isoformat(),{}).get("count",0) for day in days))
    body=[txt(40,45,"SEASON  ·  26 WEEKS",12,"#54d8c0",700,2),*rows,
          txt(650,111,"CURRENT STREAK",10,"#81a39a",700,1.5),txt(650,139,f"{streak} days",22,"#e1f2ec",700),
          txt(650,181,"CONTRIBUTIONS · LAST 12 MONTHS",10,"#81a39a",700,1),txt(650,211,str(total),24,"#35d8b2",700),
          txt(650,250,"ACTIVITY FROM PUBLIC GITHUB DATA",9,"#6f9087",600,1)]
    return wrap_svg(1000,285,''.join(body),"26-week contribution activity and current streak")

def make_socials():
    body=[txt(36,42,"OPEN CHANNELS",12,"#53d8c1",700,2),
          txt(36,85,"LINKEDIN",12,"#72ddc7",700,1),txt(36,108,"ashwini-priya-013868431",15,"#d9eee7"),
          txt(390,85,"LEETCODE",12,"#72ddc7",700,1),txt(390,108,"wFt7jnH3AI",15,"#d9eee7"),
          txt(710,85,"EMAIL",12,"#72ddc7",700,1),txt(710,108,"ashwinibacha12@gmail.com",15,"#d9eee7")]
    return wrap_svg(1000,140,''.join(body),"LinkedIn, LeetCode, and email links")

def make_readme(total, streak):
    return f'''<!-- Generated by generate_profile.py. Cards share one collector palette and are grouped by profile section. -->

<div align="center">
  <img src="cards/hero.svg" alt="Ashwini Priya Bacha collector edition profile header: Python and HTML developer, 2 stars, 0 followers, {total} contributions, and a {streak} day streak" width="100%">
</div>

<div align="center">
  <img src="cards/collector.svg" alt="Collector card: Computer Science undergraduate exploring AI and software development" width="100%">
</div>

### `01 / PROJECT DECK`

<table>
  <tr>
    <td width="50%"><a href="https://github.com/Ashwini-PriyaBacha/GPT_FROM_SCRATCH"><img src="cards/project_gpt.svg" alt="GPT from Scratch: character-level GPT and Shakespeare text generator in PyTorch" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/Ashwini-PriyaBacha/Neural-Network-From-Scratch"><img src="cards/project_neural_network.svg" alt="Neural Network from Scratch: NumPy MNIST neural network" width="100%"></a></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://github.com/Ashwini-PriyaBacha/GoogleCTF"><img src="cards/project_googlectf.svg" alt="GoogleCTF: beginner CTF password challenge with Netcat and Python" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/Ashwini-PriyaBacha/Steganography_Project"><img src="cards/project_steganography.svg" alt="Steganography project: AES-encrypted message hiding with invisible Unicode" width="100%"></a></td>
  </tr>
</table>

### `02 / POWERS`

<img src="cards/skills.svg" alt="Programming, AI and machine learning, generative AI, web, data, and design skills" width="100%">

### `03 / RESEARCH FILE`

**Cross-Silo Federated Learning for Intrusion Detection** — comparative study against centralized baselines, with an interest in Secure Aggregation, Differential Privacy, and Homomorphic Encryption.

<img src="cards/research.svg" alt="Federated learning intrusion detection research card" width="100%">

### `04 / SEASON RECORD`

<img src="cards/activity.svg" alt="Contribution activity over 26 weeks, current streak, and last 12 months total" width="100%">

### `05 / OPEN CHANNELS`

<p align="center">
  <a href="https://www.linkedin.com/in/ashwini-priya-013868431">LinkedIn</a> ·
  <a href="https://leetcode.com/u/wFt7jnH3AI/">LeetCode</a> ·
  <a href="mailto:ashwinibacha12@gmail.com">Email</a>
</p>

<img src="cards/socials.svg" alt="LinkedIn, LeetCode, and email" width="100%">

<div align="center"><sub>COLLECTOR'S EDITION · RECORD 001 · STILL IN PROGRESS</sub></div>
'''

def load_data(skip_network):
    path=ROOT/"contribution-data.json"
    if not skip_network:
        try:
            req=urllib.request.Request(f"https://github-contributions-api.jogruber.de/v4/{USERNAME}?y=last",headers={"User-Agent":"profile-readme-generator"})
            with urllib.request.urlopen(req,timeout=10) as response:
                data=json.load(response)
            path.write_text(json.dumps(data),encoding="utf-8")
            return data
        except Exception as exc:
            print(f"Contribution refresh skipped: {exc}")
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"total":{"lastYear":67},"contributions":[]}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--skip-network",action="store_true",help="use the contribution-data.json already in this folder")
    args=parser.parse_args()
    CARDS.mkdir(exist_ok=True)
    data=load_data(args.skip_network)
    # Save the hero with the live contribution total and current streak.
    counts={x["date"]:x.get("count",0) for x in data.get("contributions",[])}
    streak=0; d=date.today()
    while counts.get(d.isoformat(),0)>0:
        streak+=1; d-=timedelta(days=1)
    total=data.get("total",{}).get("lastYear",67)
    outputs={"hero.svg":make_hero({"stars":2,"followers":0,"contributions":total},streak),"collector.svg":make_collector(),"skills.svg":make_skills(),"research.svg":make_research(),"activity.svg":make_activity(data),"socials.svg":make_socials()}
    for filename,project in zip(("project_gpt.svg","project_neural_network.svg","project_googlectf.svg","project_steganography.svg"),PROJECTS):
        outputs[filename]=make_project(project)
    for name,svg in outputs.items():
        (CARDS/name).write_text(svg,encoding="utf-8")
        print(f"Created cards/{name}")
    (ROOT/"README.md").write_text(make_readme(total,streak),encoding="utf-8")
    print("Created cards/hero.svg and README.md")

if __name__=="__main__":
    main()
