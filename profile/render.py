#!/usr/bin/env python3
"""
GitHub Profile README Generator
Generates animated SVG cards for GitHub profile README.
"""
import os
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = os.environ.get('GH_USERNAME', 'jaganahemanthkumar856-netizen')

# Standard GitHub README width is roughly 850px.
# We'll use a consistent width and varying heights for different cards.
CARD_WIDTH = 850

COLORS = {
    'card_bg': '#0F1012',
    'card_border': '#26292E',
    'text': '#F3EEE6',
    'muted': '#A29C94',
    'tangerine': '#FF8A3D',
    'butter': '#FFD45C',
    'sage': '#8FD694',
    'blush': '#FF9EB1',
    'heat_1': '#1C1E22',
    'heat_2': '#2E4429',
    'heat_3': '#4C7A38',
    'heat_4': '#8FD694',
    'heat_5': '#FFD45C',
    'heat_6': '#FF8A3D',
}

CARDS_DIR = Path('profile/cards')
CARDS_DIR.mkdir(parents=True, exist_ok=True)

def svg_header(width=CARD_WIDTH, height=400):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="100%" height="' + str(height) + '" viewBox="0 0 ' + str(width) + ' ' + str(height) + '" '
        'style="background:' + COLORS['card_bg'] + '; border:1px solid ' + COLORS['card_border'] + '; '
        'border-radius:18px; overflow:hidden; display:block;">\n'
        '<style>\n'
        '  @keyframes fade { 0%, 100% { opacity: 0.7; } 50% { opacity: 1; } }\n'
        '  @keyframes scan { 0% { transform: translateX(-100%); } 100% { transform: translateX(100%); } }\n'
        '  @keyframes bounce { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-5px); } }\n'
        '</style>\n'
    )

def svg_footer():
    return '</svg>\n'

def rect(x, y, w, h, fill=COLORS['card_bg'], rx=0, opacity=None, extra=""):
    op = ' opacity="' + str(opacity) + '"' if opacity else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" rx="{rx}"{op} {extra}/>'

def text(x, y, content, font_family='system-ui, sans-serif', font_size=32, fill=COLORS['text'],
         font_weight='500', text_anchor='middle', dominant_baseline='middle',
         letter_spacing=0, extra=""):
    return (
        f'<text x="{x}" y="{y}" font-family="{font_family}" font-size="{font_size}" '
        f'font-weight="{font_weight}" fill="{fill}" text-anchor="{text_anchor}" '
        f'dominant-baseline="{dominant_baseline}" letter-spacing="{letter_spacing}" {extra}>'
        f'{escape(content)}</text>'
    )

def text_mono(x, y, content, font_size=24, fill=COLORS['muted'], **kwargs):
    return text(x, y, content, font_family='ui-monospace, SFMono-Regular, monospace', font_size=font_size,
                fill=fill, font_weight='500', **kwargs)

# ---------------------------------------------------------------------------
# Card 1: Header
# ---------------------------------------------------------------------------
def card_header(user_data):
    w, h = CARD_WIDTH, 420
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)

    # Avatar Group
    avatar_cx, avatar_cy, avatar_r = 180, 210, 100

    # Gradient Ring
    svg += f'''
    <defs>
      <linearGradient id="ring-grad" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" stop-color="{COLORS['tangerine']}" />
        <stop offset="50%" stop-color="{COLORS['butter']}" />
        <stop offset="100%" stop-color="{COLORS['sage']}" />
      </linearGradient>
    </defs>
    <circle cx="{avatar_cx}" cy="{avatar_cy}" r="{avatar_r + 15}" fill="none" stroke="url(#ring-grad)" stroke-width="6">
      <animateTransform attributeName="transform" type="rotate" from="0 {avatar_cx} {avatar_cy}" to="360 {avatar_cx} {avatar_cy}" dur="15s" repeatCount="indefinite" />
    </circle>
    '''

    # Radial Contribution Halo (52 bars)
    for i in range(52):
        angle = (i / 52) * 360
        bar_len = 15
        bar_w = 4
        dist = avatar_r + 25
        heat = COLORS['heat_' + str((i % 6) + 1)]
        svg += f'''
        <rect x="{avatar_cx + dist}" y="{avatar_cy - bar_w/2}" width="{bar_len}" height="{bar_w}" fill="{heat}" rx="2" transform="rotate({angle}, {avatar_cx}, {avatar_cy})">
          <animate attributeName="opacity" values="0.3;1;0.3" dur="3s" begin="{i * 0.1}s" repeatCount="indefinite" />
        </rect>
        '''

    # Avatar circle with scan sweep
    svg += f'''
    <clipPath id="avatar-clip">
      <circle cx="{avatar_cx}" cy="{avatar_cy}" r="{avatar_r}" />
    </clipPath>
    <g clip-path="url(#avatar-clip)">
      <image href="{user_data.get('avatar_url')}" x="{avatar_cx - avatar_r}" y="{avatar_cy - avatar_r}" width="{avatar_r*2}" height="{avatar_r*2}" />
      <rect x="0" y="0" width="40" height="{h}" fill="white" opacity="0.2" transform="translate(-100, 0)">
        <animateTransform attributeName="transform" type="translate" from="-200 0" to="{w} 0" dur="4s" repeatCount="indefinite" />
      </rect>
    </g>
    '''

    # Right side content
    tx = 350
    svg += text_mono(tx, 90, "~/github $ whoami", font_size=20, fill=COLORS['tangerine'], text_anchor='start')
    svg += text(tx, 150, user_data.get('name', 'Hemanth Kumar Jagana'), font_size=52, font_weight='800', text_anchor='start')
    svg += text_mono(tx, 205, user_data.get('bio', ''), font_size=22, fill=COLORS['muted'], text_anchor='start')

    # Info lines with small icons (represented as simple shapes)
    lines = [
        ("📍 India", 260),
        ("🎓 College of Engineering", 290),
        ("📚 Learning: Production AI Systems", 320)
    ]
    for txt, y in lines:
        svg += text(tx, y, txt, font_size=18, fill=COLORS['text'], text_anchor='start')

    # Stats row
    stats = [
        ("Followers", str(user_data.get('followers', 0))),
        ("Stars", str(user_data.get('stars', 0))),
        ("Repos", str(user_data.get('repos', 0))),
        ("Contribs", str(user_data.get('contributions', 0)))
    ]
    for i, (label, val) in enumerate(stats):
        sx = tx + i * 110
        svg += text(sx, 370, val, font_size=24, font_weight='700', fill=COLORS['text'], text_anchor='start')
        svg += text(sx, 390, label, font_size=14, fill=COLORS['muted'], text_anchor='start')

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Card 2: About Chat
# ---------------------------------------------------------------------------
def card_about(user_data):
    w, h = CARD_WIDTH, 420
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)

    # Header bar
    svg += rect(0, 0, w, 60, fill=COLORS['card_border'])
    svg += f'<circle cx="30" cy="30" r="6" fill="{COLORS['sage']}"><animate attributeName="opacity" values="0.4;1;0.4" dur="2s" repeatCount="indefinite"/></circle>'
    svg += text_mono(50, 30, "online · usually replies in a commit", font_size=18, fill=COLORS['muted'], text_anchor='start')

    bubbles = [
        ("What do you work on?", False),
        ("AI/ML, Computer Vision & Automation", True),
        ("Core tech stack?", False),
        ("Python, TensorFlow, PyTorch, OpenCV", True),
        ("Current focus?", False),
        ("Production-grade AI & Document OCR", True),
        ("Looking to collaborate?", False),
        ("Open source ML projects & AI tools", True)
    ]

    by = 100
    for i, (msg, is_right) in enumerate(bubbles):
        bx = w - 400 if is_right else 40
        color = COLORS['tangerine'] if is_right else COLORS['card_border']
        svg += f'''
        <g opacity="0">
          <rect x="{bx}" y="{by}" width="360" height="45" rx="12" fill="{color}" />
          <text x="{bx + 20}" y="{by + 23}" font-family="system-ui" font-size="16" fill="white" dominant-baseline="middle">{msg}</text>
          <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="{i*1.5}s" fill="freeze" />
          <animateTransform attributeName="transform" type="translate" from="0 20" to="0 0" dur="0.5s" begin="{i*1.5}s" fill="freeze" />
        </g>
        '''
        by += 60

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Card 3: Tech Stack
# ---------------------------------------------------------------------------
def card_tech_stack(user_data):
    w, h = CARD_WIDTH, 400
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w/2, 50, "Tech Stack & Ecosystem", font_size=32, font_weight='700')

    categories = [
        ("Languages", ["Python", "Java", "JS", "TS", "SQL", "HTML/CSS"]),
        ("AI / ML / CV", ["TensorFlow", "PyTorch", "OpenCV", "Scikit", "Pandas", "NumPy"]),
        ("Tools", ["Git", "GitHub", "VS Code", "Jupyter", "Docker", "Linux"])
    ]

    for ci, (cat, items) in enumerate(categories):
        cx = 60 + ci * 260
        svg += text(cx, 100, cat, font_size=20, font_weight='600', fill=COLORS['tangerine'], text_anchor='start')
        for ii, item in enumerate(items):
            iy = 140 + ii * 40
            svg += f'''
            <g transform="translate({cx}, {iy})">
              <rect x="0" y="0" width="220" height="32" rx="8" fill="{COLORS['card_border']}" />
              <text x="40" y="17" font-family="system-ui" font-size="14" fill="white" dominant-baseline="middle">{item}</text>
              <circle cx="20" cy="16" r="4" fill="{COLORS['butter']}" />
            </g>
            '''

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Card 4: Stats & Languages
# ---------------------------------------------------------------------------
def card_stats(user_data):
    w, h = CARD_WIDTH, 380
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)

    # Left: Stats
    svg += text(210, 60, "GitHub Stats", font_size=28, font_weight='700')
    stats = [
        ("Commits", user_data.get('contributions', 1250), COLORS['tangerine']),
        ("PRs", 45, COLORS['butter']),
        ("Issues", 30, COLORS['sage']),
        ("Stars", 125, COLORS['blush'])
    ]
    for i, (label, val, col) in enumerate(stats):
        sy = 120 + i * 60
        svg += rect(60, sy, 300, 45, rx=10, fill=COLORS['card_border'])
        svg += rect(60, sy, 200, 45, rx=10, fill=col, opacity=0.8)
        svg += text(75, sy + 23, label, font_size=16, text_anchor='start')
        svg += text(345, sy + 23, str(val), font_size=18, font_weight='700', text_anchor='end')

    # Right: Languages
    svg += text(640, 60, "Top Languages", font_size=28, font_weight='700')
    langs = [("Python", 65, COLORS['tangerine']), ("Java", 20, COLORS['butter']), ("Web", 10, COLORS['sage']), ("Other", 5, COLORS['muted'])]
    for i, (name, pct, col) in enumerate(langs):
        sy = 120 + i * 60
        bw = 300
        svg += text(490, sy + 23, name, font_size=16, text_anchor='start')
        svg += rect(580, sy + 15, bw, 15, rx=7, fill=COLORS['card_border'])
        svg += rect(580, sy + 15, (pct/100)*bw, 15, rx=7, fill=col)
        svg += text(580 + bw + 15, sy + 23, f"{pct}%", font_size=14, text_anchor='start')

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Card 5: Streak
# ---------------------------------------------------------------------------
def card_streak(user_data):
    w, h = CARD_WIDTH, 220
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)

    streak = user_data.get('streak', 45)

    # Animated Flame
    svg += f'''
    <g transform="translate(100, 110)">
      <path d="M0 0 Q 30 -60 0 -100 Q -30 -60 0 0 Z" fill="{COLORS['tangerine']}">
        <animate attributeName="d" values="M0 0 Q 30 -60 0 -100 Q -30 -60 0 0 Z; M0 0 Q 35 -55 0 -95 Q -35 -55 0 0 Z; M0 0 Q 30 -60 0 -100 Q -30 -60 0 0 Z" dur="1s" repeatCount="indefinite" />
      </path>
    </g>
    '''

    svg += text(w/2 - 100, 100, "Current Streak", font_size=20, fill=COLORS['muted'])
    svg += text(w/2 - 100, 150, f"{streak} Days", font_size=48, font_weight='800', fill=COLORS['tangerine'])

    svg += rect(w/2 + 50, 60, 2, 100, fill=COLORS['card_border'])

    svg += text(w/2 + 200, 100, "Longest Streak", font_size=20, fill=COLORS['muted'])
    svg += text(w/2 + 200, 150, "60 Days", font_size=48, font_weight='800', fill=COLORS['butter'])

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Card 6: Contribution Tetris
# ---------------------------------------------------------------------------
def card_tetris(user_data):
    w, h = CARD_WIDTH, 350
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w/2, 50, "Contribution Tetris", font_size=28, font_weight='700')

    cols = 53
    rows = 7
    size = 12
    gap = 3
    ox, oy = 40, 140

    # Grid
    for c in range(cols):
        for r in range(rows):
            heat = COLORS['heat_' + str((c + r) % 6 + 1)]
            svg += rect(ox + c * (size + gap), oy + r * (size + gap), size, size, fill=heat, rx=2, extra=f'opacity="0"><animate attributeName="opacity" from="0" to="1" dur="0.2s" begin="{c*0.1}s" fill="freeze"/><animateTransform attributeName="transform" type="translate" from="0 -200" to="0 0" dur="0.5s" begin="{c*0.1}s" fill="freeze"/>')

    # Gantry Crane
    svg += f'''
    <g>
      <rect x="{ox}" y="{oy - 60}" width="{cols*(size+gap)}" height="4" fill="{COLORS['muted']}" />
      <g>
        <rect x="0" y="{oy - 70}" width="30" height="20" fill="{COLORS['butter']}" rx="4" />
        <rect x="14" y="{oy - 50}" width="2" height="40" fill="white" />
        <animateTransform attributeName="transform" type="translate" values="0 0; {cols*(size+gap)-30} 0; 0 0" dur="10s" repeatCount="indefinite" />
      </g>
    </g>
    '''

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Card 7: Contribution Activity
# ---------------------------------------------------------------------------
def card_activity(user_data):
    w, h = CARD_WIDTH, 320
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w/2, 50, "Contribution Activity (Last 60 Days)", font_size=28, font_weight='700')

    # Trend line / Ribbon
    pts = ""
    points = []
    for i in range(60):
        vx = 60 + i * 12.5
        val = 15 + (math.sin(i/5) * 5 + math.cos(i/3) * 5) + (10 if i == 45 else 0) # Fake data with a peak
        vy = 240 - val * 4
        pts += f"{vx},{vy} "
        points.append((vx, vy))

    svg += f'''
    <path d="M 60 240 L {pts} L {60 + 59 * 12.5} 240 Z" fill="url(#activity-grad)" opacity="0.3" />
    <polyline points="{pts}" fill="none" stroke="{COLORS['butter']}" stroke-width="4" stroke-linejoin="round" />
    <circle cx="{points[45][0]}" cy="{points[45][1]}" r="6" fill="{COLORS['tangerine']}">
      <animate attributeName="r" values="6;10;6" dur="2s" repeatCount="indefinite" />
    </circle>
    <text x="{points[45][0]}" y="{points[45][1] - 15}" font-family="system-ui" font-size="14" fill="{COLORS['tangerine']}" text-anchor="middle" font-weight="700">PEAK: 28</text>
    <defs>
      <linearGradient id="activity-grad" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" stop-color="{COLORS['butter']}" />
        <stop offset="100%" stop-color="transparent" />
      </linearGradient>
    </defs>
    '''

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Card 8: Trophy Cabinet
# ---------------------------------------------------------------------------
def card_trophies(user_data):
    w, h = CARD_WIDTH, 350
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w/2, 50, "Trophy Cabinet", font_size=28, font_weight='700')

    trophies = [
        ("Commits", "Gold", COLORS['heat_6']),
        ("Stars", "Silver", COLORS['muted']),
        ("PRs", "Bronze", "#CD7F32"),
        ("Repos", "Silver", COLORS['muted']),
        ("Followers", "Gold", COLORS['heat_6']),
        ("Issues", "Bronze", "#CD7F32")
    ]

    for i, (name, tier, col) in enumerate(trophies):
        tx = 90 + i * 135
        ty = 180
        svg += f'''
        <g transform="translate({tx}, {ty})">
          <rect x="-40" y="80" width="80" height="20" fill="{COLORS['card_border']}" rx="4" />
          <path d="M 0 0 L 30 0 L 20 60 L -20 60 L -30 0 Z" fill="{col}" stroke="white" stroke-width="1" transform="translate(0, 20)" />
          <circle cx="0" cy="0" r="25" fill="{col}" stroke="white" stroke-width="2" />
          <text x="0" y="5" font-family="system-ui" font-size="12" fill="white" font-weight="800" text-anchor="middle">{tier[0]}</text>
          <text x="0" y="120" font-family="system-ui" font-size="16" fill="white" font-weight="600" text-anchor="middle">{name}</text>
          <animateTransform attributeName="transform" type="translate" values="{tx} {ty}; {tx} {ty-10}; {tx} {ty}" dur="3s" begin="{i*0.5}s" repeatCount="indefinite" />
        </g>
        '''

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Card 9: Achievements
# ---------------------------------------------------------------------------
def card_achievements(user_data):
    w, h = CARD_WIDTH, 280
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w/2, 50, "GitHub Achievements", font_size=28, font_weight='700')

    badges = [
        ("Pull Shark", "x2"), ("Starstruck", "x3"), ("Yoda", "x2"), ("Quickdraw", "x1"), ("Arctic Vault", "x1")
    ]
    for i, (name, tier) in enumerate(badges):
        bx = 100 + i * 160
        by = 140
        svg += f'''
        <g transform="translate({bx}, {by})">
          <polygon points="0,-50 43.3,-25 43.3,25 0,50 -43.3,25 -43.3,-25" fill="{COLORS['card_border']}" stroke="{COLORS['tangerine']}" stroke-width="3" />
          <text x="0" y="5" font-family="system-ui" font-size="12" fill="white" font-weight="700" text-anchor="middle">{name}</text>
          <rect x="15" y="15" width="25" height="20" rx="10" fill="{COLORS['butter']}" />
          <text x="27.5" y="30" font-family="ui-monospace" font-size="10" fill="black" font-weight="900" text-anchor="middle">{tier}</text>
          <animateTransform attributeName="transform" type="rotate" values="0; 10; -10; 0" dur="4s" begin="{i*0.5}s" repeatCount="indefinite" />
        </g>
        '''

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Card 10: Competitive Programming
# ---------------------------------------------------------------------------
def card_competitive(user_data):
    w, h = CARD_WIDTH, 260
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w/2, 50, "Competitive Programming", font_size=28, font_weight='700')

    platforms = [
        ("LeetCode", COLORS['tangerine'], 250),
        ("CodeChef", COLORS['blush'], 1800),
        ("GFG", COLORS['sage'], 500),
        ("HackerRank", COLORS['butter'], 5)
    ]
    for i, (name, col, score) in enumerate(platforms):
        px = 60 + i * 190
        svg += f'''
        <g transform="translate({px}, 100)">
          <rect x="0" y="0" width="160" height="110" rx="15" fill="{col}" />
          <rect x="0" y="0" width="160" height="110" rx="15" fill="black" opacity="0.1" />
          <text x="80" y="40" font-family="system-ui" font-size="20" fill="white" font-weight="800" text-anchor="middle">{name}</text>
          <text x="80" y="80" font-family="ui-monospace" font-size="24" fill="white" font-weight="900" text-anchor="middle">{score}</text>
          <animateTransform attributeName="transform" type="translate" values="0 0; 0 -5; 0 0" dur="2s" begin="{i*0.5}s" repeatCount="indefinite" />
        </g>
        '''

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Card 11: Projects
# ---------------------------------------------------------------------------
def card_projects(user_data):
    w, h = CARD_WIDTH, 420
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w/2, 50, "Featured Projects", font_size=28, font_weight='700')

    projs = [
        ("SMART_ATM", "ATM Cheque Deposit with OCR", "Python", COLORS['tangerine']),
        ("FaceAttend", "AI Face-Rec Attendance System", "ML/CV", COLORS['blush']),
        ("DailyPractice", "Algo & Data Structures Repo", "Java", COLORS['sage']),
        ("ChatBot", "Deep Learning NLP Assistant", "TensorFlow", COLORS['butter'])
    ]

    for i, (name, desc, lang, col) in enumerate(projs):
        px = 40 + (i%2) * 400
        py = 100 + (i//2) * 140
        svg += f'''
        <g transform="translate({px}, {py})">
          <rect x="0" y="0" width="370" height="110" rx="16" fill="{COLORS['card_border']}" stroke="{col}" stroke-width="1" />
          <rect x="0" y="0" width="10" height="110" rx="5" fill="{col}" />
          <text x="25" y="40" font-family="system-ui" font-size="20" fill="white" font-weight="700" text-anchor="start">{name}</text>
          <text x="25" y="70" font-family="system-ui" font-size="14" fill="{COLORS['muted']}" text-anchor="start">{desc}</text>
          <text x="345" y="90" font-family="ui-monospace" font-size="14" fill="{col}" font-weight="800" text-anchor="end">{lang}</text>
        </g>
        '''

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Card 12: Links
# ---------------------------------------------------------------------------
def card_links(user_data):
    w, h = CARD_WIDTH, 200
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)

    links = ["Email", "LinkedIn", "LeetCode", "CodeChef", "GFG", "HackerRank", "GitHub"]
    for i, name in enumerate(links):
        lx = 40 + i * 110
        svg += f'''
        <g transform="translate({lx}, 60)">
          <rect x="0" y="0" width="100" height="40" rx="20" fill="{COLORS['card_border']}" stroke="{COLORS['tangerine']}" stroke-width="1" />
          <text x="50" y="25" font-family="system-ui" font-size="14" fill="white" font-weight="600" text-anchor="middle">{name}</text>
          <animate attributeName="filter" values="drop-shadow(0 0 0px orange); drop-shadow(0 0 5px orange); drop-shadow(0 0 0px orange)" dur="2s" begin="{i*0.3}s" repeatCount="indefinite" />
        </g>
        '''

    svg += text_mono(w/2, 160, "Thanks for stopping by — let's build something that scales.", font_size=18, fill=COLORS['muted'])

    svg += svg_footer()
    return svg

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    user_data = {
        'name': 'Hemanth Kumar Jagana',
        'bio': 'AI | Machine Learning | Deep Learning | Python Developer',
        'avatar_url': f'https://avatars.githubusercontent.com/{USERNAME}?v=4',
        'followers': 3017, 'stars': 125, 'repos': 7, 'contributions': 1250, 'streak': 45
    }

    cards = [
        ('header', card_header(user_data)),
        ('about', card_about(user_data)),
        ('tech-stack', card_tech_stack(user_data)),
        ('stats', card_stats(user_data)),
        ('streak', card_streak(user_data)),
        ('tetris', card_tetris(user_data)),
        ('activity', card_activity(user_data)),
        ('trophies', card_trophies(user_data)),
        ('achievements', card_achievements(user_data)),
        ('competitive', card_competitive(user_data)),
        ('projects', card_projects(user_data)),
        ('links', card_links(user_data))
    ]

    for name, content in cards:
        card_path = CARDS_DIR / (name + '.svg')
        with open(card_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print('Generated ' + str(card_path))

    # Construct README.md
    readme = '# Hi there 👋 I am **' + user_data['name'] + '**\n\n'
    readme += '> ' + user_data['bio'] + '\n\n'
    readme += '## 🚀 Professional Developer Dashboard\n\n'

    for name, _ in cards:
        readme += f'<p align="center">\n  <img src="profile/cards/{name}.svg" width="100%" />\n</p>\n\n'

    readme += '---\n\n*Generated with animated SVG cards powered by Python*\n'

    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(readme)

    print('Generated README.md')
    print('All cards generated successfully!')

if __name__ == '__main__':
    main()
