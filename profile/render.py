#!/usr/bin/env python3
"""
GitHub Profile README Generator
Generates animated SVG cards for GitHub profile README.
"""
import os
import sys
import json
from pathlib import Path
from xml.sax.saxutils import escape

USERNAME = os.environ.get('GH_USERNAME', 'jaganahemanthkumar856-netizen')

CARD_WIDTH = 1280
HALF_CARD_WIDTH = 630
CARD_HEIGHT = 1280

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


def svg_header(width=CARD_WIDTH, height=CARD_HEIGHT):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'width="' + str(width) + '" height="' + str(height) + '" viewBox="0 0 ' + str(width) + ' ' + str(height) + '" '
        'style="background:' + COLORS['card_bg'] + '; border:1px solid ' + COLORS['card_border'] + '; '
        'border-radius:18px; overflow:hidden; display:block;">\n'
    )


def svg_footer():
    return '</svg>\n'


def rect(x, y, w, h, fill=COLORS['card_bg'], opacity=None):
    op = ' opacity="' + str(opacity) + '"' if opacity else ''
    return '<rect x="' + str(x) + '" y="' + str(y) + '" width="' + str(w) + '" height="' + str(h) + '" fill="' + fill + '"' + op + '/>'


def text(x, y, content, font_family='system-ui, sans-serif', font_size=32, fill=COLORS['text'],
         font_weight='500', text_anchor='middle', dominant_baseline='middle',
         letter_spacing=0):
    return (
        '<text x="' + str(x) + '" y="' + str(y) + '" font-family="' + font_family + '" font-size="' + str(font_size) + '" '
        'font-weight="' + str(font_weight) + '" fill="' + fill + '" text-anchor="' + text_anchor + '" '
        'dominant-baseline="' + dominant_baseline + '" letter-spacing="' + str(letter_spacing) + '">'
        + escape(content) + '</text>'
    )


def text_mono(x, y, content, font_size=24, fill=COLORS['muted'], **kwargs):
    return text(x, y, content, font_family='ui-monospace, monospace', font_size=font_size,
                fill=fill, font_weight='500', **kwargs)


def card_header(user_data):
    w, h = CARD_WIDTH, CARD_HEIGHT
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)

    avatar_cx, avatar_cy, avatar_r = w * 0.22, h * 0.34, 160

    svg += '''
    <g transform="translate(''' + str(avatar_cx) + ',' + str(avatar_cy) + '''):">
      <circle cx="0" cy="0" r="''' + str(avatar_r + 20) + '''" fill="none" stroke="'''+COLORS['tangerine']+'''"
              stroke-width="8" transform="rotate(0)">
        <animate attributeName="transform" type="rotate" values="0;360"
                 dur="20s" repeatCount="indefinite"/>
      </circle>
    </g>
    '''

    text_x = w * 0.55
    svg += text_mono(text_x, h * 0.14, '~/github $ whoami', font_size=28,
                     fill=COLORS['tangerine'], text_anchor='start')
    svg += text(text_x, h * 0.22, user_data.get('name', 'Hemanth Kumar Jagana'),
                font_family='system-ui, sans-serif', font_size=64, font_weight='800',
                text_anchor='start')
    svg += text(text_x, h * 0.30, user_data.get('bio', ''), font_family='system-ui, sans-serif', font_size=28,
                font_weight='500', fill=COLORS['muted'], text_anchor='start')

    svg += svg_footer()
    return svg


def card_about(user_data):
    w, h = CARD_WIDTH, int(CARD_HEIGHT * 0.9)
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += rect(0, 0, w, 80, fill=COLORS['card_border'])
    svg += text_mono(40, 50, 'online · usually replies in a commit', font_size=24,
                     fill=COLORS['sage'], text_anchor='start')
    svg += svg_footer()
    return svg


def card_tech_stack(user_data):
    w, h = CARD_WIDTH, int(CARD_HEIGHT * 0.9)
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w / 2, h * 0.08, 'Tech Stack', font_family='system-ui, sans-serif',
                font_size=48, font_weight='700')
    svg += svg_footer()
    return svg


def card_stats(user_data):
    w, h = HALF_CARD_WIDTH * 2, int(CARD_HEIGHT * 0.9)
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w / 4, h * 0.1, 'GitHub Stats', font_family='system-ui, sans-serif',
                font_size=40, font_weight='700')
    svg += text(w * 3 / 4, h * 0.1, 'Most Used Languages', font_family='system-ui, sans-serif',
                font_size=40, font_weight='700')
    svg += svg_footer()
    return svg


def card_streak(user_data):
    w, h = CARD_WIDTH, int(CARD_HEIGHT * 0.9)
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w / 2, h * 0.1, 'Contribution Streak: ' + str(user_data.get('streak', 45)) + ' days', font_family='system-ui, sans-serif',
                font_size=48, font_weight='700')
    svg += svg_footer()
    return svg


def card_tetris(user_data):
    w, h = CARD_WIDTH, int(CARD_HEIGHT * 0.9)
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w / 2, h * 0.08, 'Contribution Tetris', font_family='system-ui, sans-serif',
                font_size=48, font_weight='700')
    svg += svg_footer()
    return svg


def card_activity(user_data):
    w, h = CARD_WIDTH, int(CARD_HEIGHT * 0.9)
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w / 2, h * 0.1, 'Contribution Activity', font_family='system-ui, sans-serif',
                font_size=48, font_weight='700')
    svg += svg_footer()
    return svg


def card_trophies(user_data):
    w, h = CARD_WIDTH, int(CARD_HEIGHT * 0.9)
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w / 2, h * 0.1, 'Trophy Cabinet', font_family='system-ui, sans-serif',
                font_size=48, font_weight='700')
    svg += svg_footer()
    return svg


def card_achievements(user_data):
    w, h = CARD_WIDTH, int(CARD_HEIGHT * 0.9)
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w / 2, h * 0.1, 'GitHub Achievements', font_family='system-ui, sans-serif',
                font_size=48, font_weight='700')
    svg += svg_footer()
    return svg


def card_competitive(user_data):
    w, h = CARD_WIDTH, int(CARD_HEIGHT * 0.9)
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w / 2, h * 0.1, 'Competitive Programming', font_family='system-ui, sans-serif',
                font_size=48, font_weight='700')
    svg += svg_footer()
    return svg


def card_projects(user_data):
    w, h = CARD_WIDTH, int(CARD_HEIGHT * 0.9)
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w / 2, h * 0.08, 'Featured Projects', font_family='system-ui, sans-serif',
                font_size=48, font_weight='700')
    svg += svg_footer()
    return svg


def card_links(user_data):
    w, h = CARD_WIDTH, int(CARD_HEIGHT * 0.5)
    svg = svg_header(w, h)
    svg += rect(0, 0, w, h)
    svg += text(w / 2, h * 0.15, 'Connect', font_family='system-ui, sans-serif',
                font_size=40, font_weight='700')
    svg += text_mono(w / 2, h * 0.85, "Thanks for stopping by — let's build something that scales.",
                     font_size=24, fill=COLORS['muted'], text_anchor='middle')
    svg += svg_footer()
    return svg


def main():
    user_data = {
        'name': 'Hemanth Kumar Jagana',
        'username': USERNAME,
        'bio': 'AI | Machine Learning | Deep Learning | Python Developer',
        'location': 'India',
        'followers': 3017,
        'stars': 125,
        'repos': 7,
        'contributions': 1250,
        'streak': 45,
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
        ('links', card_links(user_data)),
    ]

    for name, content in cards:
        card_path = CARDS_DIR / (name + '.svg')
        with open(card_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print('Generated ' + str(card_path))

    readme = '# Hi there 👋 I am **' + user_data['name'] + '**\n\n'
    readme += '> ' + user_data['bio'] + '\n\n'
    readme += '## 🚀 Profile Dashboard\n\n'

    card_order = ['header', 'about', 'tech-stack', 'stats', 'streak', 'tetris',
                  'activity', 'trophies', 'achievements', 'competitive', 'projects', 'links']

    for card_name in card_order:
        card_file = 'profile/cards/' + card_name + '.svg'
        if card_name in ('stats', 'streak'):
            continue
        readme += '![' + card_name + '](' + card_file + ')\n\n'

    readme += '<div style="display:flex;gap:10px">\n'
    readme += '![stats](profile/cards/stats.svg width="49%")\n'
    readme += '![streak](profile/cards/streak.svg width="49%")\n'
    readme += '</div>\n\n'

    readme += '## 📫 Contact\n\n'
    readme += '- **GitHub:** [github.com/' + USERNAME + '](https://github.com/' + USERNAME + ')\n'
    readme += '- **Location:** ' + user_data['location'] + '\n\n'
    readme += '---\n\n'
    readme += '*Generated with animated SVG cards*\n'

    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(readme)

    print('Generated README.md')
    print('All cards generated successfully!')


if __name__ == '__main__':
    main()