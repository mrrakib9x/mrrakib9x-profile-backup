import base64
import os
import urllib.request
from xml.sax.saxutils import escape

WHITE = '#f4f8ff'
MUTED = '#9db4d0'
BLUE = '#2f7bff'
LIGHT = '#7db4ff'
RED = '#ff2b3a'
ORANGE = '#ff8a1e'
PANEL = '#0a1830'
STROKE = '#21466e'


def avatar_data():
    request = urllib.request.Request(
        'https://github.com/mrrakib9x.png?size=640',
        headers={'User-Agent': 'mrrakib9x-profile-builder'},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        data = response.read()
    mime = 'image/png' if data.startswith(b'\x89PNG') else 'image/jpeg'
    return 'data:' + mime + ';base64,' + base64.b64encode(data).decode('ascii')


PHOTO = avatar_data()


def text(x, y, value, size=20, fill=WHITE, weight=700, anchor='start', spacing=0):
    return (
        f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" '
        f'font-size="{size}" font-weight="{weight}" fill="{fill}" '
        f'text-anchor="{anchor}" letter-spacing="{spacing}">{escape(value)}</text>'
    )


def rect(x, y, width, height, radius=18, fill=PANEL, stroke=STROKE, opacity=1):
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.5" opacity="{opacity}"/>'
    )


def label(x, y, value):
    return rect(x, y - 14, 34, 5, 2, RED, 'none') + text(x + 48, y, value, 17, LIGHT, 800, spacing=4)


def pill(x, y, width, value, colour):
    return (
        rect(x, y, width, 42, 21, '#081426', STROKE)
        + f'<circle cx="{x + 24}" cy="{y + 21}" r="6" fill="{colour}"/>'
        + text(x + 42, y + 28, value, 16, WHITE, 800, spacing=2)
    )


def photo(x, y, width, height, radius, clip_id):
    return (
        f'<defs><clipPath id="{clip_id}"><rect x="{x}" y="{y}" width="{width}" '
        f'height="{height}" rx="{radius}"/></clipPath></defs>'
        f'<rect x="{x + 14}" y="{y + 16}" width="{width}" height="{height}" rx="{radius}" fill="{ORANGE}" opacity="0.22"/>'
        f'<image href="{PHOTO}" x="{x}" y="{y}" width="{width}" height="{height}" '
        f'preserveAspectRatio="xMidYMid slice" clip-path="url(#{clip_id})"/>'
        + rect(x, y, width, height, radius, 'none', '#3d6ea8')
    )


def base(width, height, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#08162c"/><stop offset="0.55" stop-color="#050d1d"/><stop offset="1" stop-color="#030711"/></linearGradient>
<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{RED}"/><stop offset="0.55" stop-color="{ORANGE}"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{BLUE}" stop-opacity="0.34"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="44" height="44" patternUnits="userSpaceOnUse"><path d="M44 0H0V44" fill="none" stroke="#12304f" stroke-width="1"/></pattern>
<clipPath id="card"><rect width="{width}" height="{height}" rx="28"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="{width}" height="{height}" fill="url(#bg)"/>
<rect width="{width}" height="{height}" fill="url(#grid)" opacity="0.5"/>
<ellipse cx="{width - 130}" cy="40" rx="430" ry="300" fill="url(#glow)"/>
<ellipse cx="60" cy="{height}" rx="380" ry="260" fill="url(#glow)" opacity="0.55"/>
{body}
</g>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="27" fill="none" stroke="{STROKE}" stroke-width="2"/>
</svg>\n'''


def hero():
    body = ''.join([
        label(70, 88, 'GITHUB PROFILE'),
        pill(955, 52, 175, '@mrrakib9x', BLUE),
        text(70, 190, 'MR RAKIBUL', 80, WHITE, 900),
        text(70, 274, 'HASAN', 80, WHITE, 900),
        rect(72, 298, 365, 8, 4, 'url(#accent)', 'none'),
        text(70, 352, 'RTC  \u2022  BANGLADESH', 27, LIGHT, 800, spacing=3),
        text(70, 394, "I'm Working from....", 24, MUTED, 600),
        pill(70, 428, 205, 'BANGLADESH', RED),
        pill(292, 428, 118, 'RTC', ORANGE),
        pill(427, 428, 158, 'PYTHON', BLUE),
        photo(775, 70, 355, 380, 38, 'heroPhoto'),
    ])
    return base(1200, 520, body)


def about():
    rows = [
        ('01', 'RTC', 'Organisation listed on the profile'),
        ('02', 'PYTHON', 'Language used in the public repository'),
        ('03', 'BANGLADESH', 'Location listed on the profile'),
    ]
    parts = [
        label(60, 62, 'ABOUT ME'),
        photo(60, 95, 340, 405, 30, 'aboutPhoto'),
        text(460, 150, "I'M WORKING", 56, WHITE, 900),
        text(460, 212, 'FROM....', 56, BLUE, 900),
        text(460, 258, 'MR RAKIBUL HASAN (@mrrakib9x), listed with RTC', 21, MUTED, 600),
        text(460, 290, 'and based in Bangladesh.', 21, MUTED, 600),
    ]
    for index, (number, title, detail) in enumerate(rows):
        y = 322 + index * 72
        parts.append(rect(460, y, 680, 60, 16))
        parts.append(text(486, y + 39, number, 22, RED, 900))
        parts.append(text(545, y + 27, title, 21, WHITE, 900, spacing=1))
        parts.append(text(545, y + 49, detail, 17, MUTED, 600))
    return base(1200, 560, ''.join(parts))


def stack():
    cards = [
        ('01', 'LANGUAGES', 'Python', 'Public repository language', '</>'),
        ('02', 'LIBRARIES', 'pyTelegramBotAPI', 'Requests \u2022 BeautifulSoup4', '{}'),
        ('03', 'PROJECT', 'LinkToZip', 'Public Python bot repository', 'Py'),
    ]
    parts = [
        label(60, 62, 'STACK'),
        text(60, 132, 'TOOLS CHANGE.', 52, WHITE, 900),
        text(60, 190, 'CRAFT STAYS.', 52, BLUE, 900),
        text(1140, 118, 'Verified from the public', 20, MUTED, 600, anchor='end'),
        text(1140, 150, 'LinkToZip repository.', 20, MUTED, 600, anchor='end'),
        '<ellipse cx="600" cy="252" rx="250" ry="72" fill="none" stroke="#2b5d94" stroke-width="2" stroke-dasharray="7 9"/>',
        '<polygon points="600,150 692,202 692,306 600,358 508,306 508,202" fill="#0b1e3a" stroke="#3d6ea8" stroke-width="2"/>',
        '<polygon points="600,178 664,214 664,292 600,328 536,292 536,214" fill="#071426" stroke="#21466e"/>',
        text(600, 276, 'RH', 58, WHITE, 900, anchor='middle'),
    ]
    for index, (number, title, value, detail, symbol) in enumerate(cards):
        x = 60 + index * 370
        parts.append(rect(x, 392, 340, 132, 20))
        parts.append(f'<circle cx="{x + 42}" cy="392" r="27" fill="#071426" stroke="{BLUE}" stroke-width="2"/>')
        parts.append(text(x + 42, 400, symbol, 19, LIGHT, 900, anchor='middle'))
        parts.append(text(x + 82, 424, number + '  ' + title, 16, LIGHT, 800, spacing=2))
        parts.append(text(x + 28, 466, value, 29, WHITE, 900))
        parts.append(text(x + 28, 498, detail, 17, MUTED, 600))
    return base(1200, 560, ''.join(parts))


def identity():
    stats = [('02', 'PUBLIC REPOS'), ('00', 'FOLLOWERS'), ('01', 'FOLLOWING'), ('BD', 'BANGLADESH')]
    links = [
        ('WEBSITE', 'ai.rtcai.shop'),
        ('TELEGRAM', '@rtcadmin9x'),
        ('TELEGRAM', '@rtcaiadmin'),
    ]
    rows = [('HANDLE', '@mrrakib9x'), ('LOCATION', 'Bangladesh'), ('ORGANISATION', 'RTC')]
    parts = [
        label(60, 62, 'IDENTITY / DASHBOARD'),
        rect(60, 95, 430, 465, 26, '#081426', '#3d6ea8'),
        rect(60, 95, 430, 8, 4, 'url(#accent)', 'none'),
        text(95, 140, 'MRH \u2022 ID', 18, LIGHT, 900, spacing=3),
        photo(95, 162, 158, 158, 22, 'idPhoto'),
        text(278, 196, 'MR', 31, WHITE, 900),
        text(278, 234, 'RAKIBUL', 31, WHITE, 900),
        text(278, 272, 'HASAN', 31, WHITE, 900),
        text(278, 306, '@mrrakib9x', 19, LIGHT, 800),
    ]
    for index, (title, value) in enumerate(rows):
        y = 372 + index * 48
        parts.append(text(95, y, title, 14, MUTED, 800, spacing=2))
        parts.append(text(455, y, value, 19, WHITE, 800, anchor='end'))
    barcode_x = 95
    for bar_width in [4, 2, 7, 3, 2, 5, 8, 2, 4, 6, 3, 2, 7, 4]:
        parts.append(rect(barcode_x, 512, bar_width, 30, 1, WHITE, 'none', 0.85))
        barcode_x += bar_width + 5
    parts.append(text(455, 538, 'MRH-9X', 17, MUTED, 800, anchor='end', spacing=2))
    parts.append(text(530, 140, 'PUBLIC DASHBOARD', 36, WHITE, 900))
    for index, (value, title) in enumerate(stats):
        x = 530 + index * 156
        parts.append(rect(x, 168, 140, 118, 18))
        parts.append(text(x + 70, 226, value, 42, WHITE, 900, anchor='middle'))
        parts.append(text(x + 70, 260, title, 13, MUTED, 800, anchor='middle', spacing=1))
    for index, (title, value) in enumerate(links):
        y = 318 + index * 78
        parts.append(rect(530, y, 610, 62, 16))
        parts.append(text(558, y + 39, title, 16, LIGHT, 900, spacing=2))
        parts.append(text(1112, y + 40, value, 22, WHITE, 800, anchor='end'))
    parts.append(text(530, 585, 'Counts checked when this profile was built.', 16, MUTED, 600))
    return base(1200, 620, ''.join(parts))


def connect():
    cards = [
        ('WEB', 'Website', 'ai.rtcai.shop'),
        ('TG', 'Telegram', '@rtcadmin9x'),
        ('TG', 'Telegram', '@rtcaiadmin'),
        ('GH', 'GitHub', '@mrrakib9x'),
    ]
    parts = [
        label(60, 62, 'CONNECT'),
        text(60, 150, "LET'S", 66, WHITE, 900),
        text(60, 220, 'CONNECT', 66, BLUE, 900),
        photo(60, 252, 355, 360, 30, 'connectPhoto'),
    ]
    for index, (symbol, title, value) in enumerate(cards):
        y = 92 + index * 122
        parts.append(rect(470, y, 670, 102, 20))
        parts.append(f'<circle cx="532" cy="{y + 51}" r="32" fill="#071426" stroke="{BLUE}" stroke-width="2"/>')
        parts.append(text(532, y + 59, symbol, 19, LIGHT, 900, anchor='middle'))
        parts.append(text(592, y + 43, title, 25, WHITE, 900))
        parts.append(text(592, y + 76, value, 21, MUTED, 700))
        parts.append(text(1102, y + 62, '\u2197', 30, LIGHT, 800, anchor='middle'))
    parts.append(text(470, 608, 'MR RAKIBUL HASAN  \u2022  RTC  \u2022  BANGLADESH', 17, MUTED, 800, spacing=2))
    return base(1200, 640, ''.join(parts))


def main():
    os.makedirs('assets', exist_ok=True)
    files = {
        'assets/hero.svg': hero(),
        'assets/about.svg': about(),
        'assets/stack.svg': stack(),
        'assets/id-dashboard.svg': identity(),
        'assets/connect.svg': connect(),
    }
    for path, content in files.items():
        with open(path, 'w', encoding='utf-8') as handle:
            handle.write(content)
        print('wrote', path)


if __name__ == '__main__':
    main()
