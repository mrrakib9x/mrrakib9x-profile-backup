import base64
import io
import os
from xml.sax.saxutils import escape

from PIL import Image, ImageOps
from rembg import new_session, remove

WHITE = '#f4f8ff'
MUTED = '#9db4d0'
BLUE = '#2f7bff'
LIGHT = '#7db4ff'
RED = '#ff2b3a'
ORANGE = '#ff8a1e'
PANEL = '#0a1830'
STROKE = '#21466e'
PORTRAITS = 'assets/portraits/'
ID_PORTRAIT = PORTRAITS + 'file_00000000cd748211b2a9dd88eec2142c.png'
AVATAR_PORTRAIT = PORTRAITS + 'file_0000000085d08211a83c7562b2127e68.png'
CONNECT_PORTRAIT = PORTRAITS + 'file_00000000f8748211bce735b646beeed0.png'
HERO_PORTRAIT = PORTRAITS + 'file_00000000a2108211b4929009df90b16d.png'
SESSION = new_session('u2net_human_seg')


def data_uri(image, image_format):
    buffer = io.BytesIO()
    if image_format == 'JPEG':
        image.save(buffer, format='JPEG', quality=86, optimize=True)
        mime = 'image/jpeg'
    else:
        image.save(buffer, format='PNG', optimize=True)
        mime = 'image/png'
    return 'data:' + mime + ';base64,' + base64.b64encode(buffer.getvalue()).decode('ascii')


def boxed(path, width=640, height=640):
    image = Image.open(path).convert('RGB')
    image = ImageOps.fit(image, (width, height), centering=(0.5, 0.35))
    return data_uri(image, 'JPEG')


def cutout(path):
    image = Image.open(path).convert('RGBA')
    image = remove(image, session=SESSION)
    bounds = image.getchannel('A').getbbox()
    if bounds:
        image = image.crop(bounds)
    image.thumbnail((760, 760), Image.LANCZOS)
    return data_uri(image, 'PNG')


HERO_PHOTO = cutout(HERO_PORTRAIT)
CONNECT_PHOTO = cutout(CONNECT_PORTRAIT)
ID_PHOTO = cutout(ID_PORTRAIT)
ABOUT_PHOTO = cutout(AVATAR_PORTRAIT)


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


def photo(x, y, width, height, radius, clip_id, data):
    return (
        f'<defs><clipPath id="{clip_id}"><rect x="{x}" y="{y}" width="{width}" '
        f'height="{height}" rx="{radius}"/></clipPath></defs>'
        f'<image href="{data}" x="{x}" y="{y}" width="{width}" height="{height}" '
        f'preserveAspectRatio="xMidYMid slice" clip-path="url(#{clip_id})"/>'
        + rect(x, y, width, height, radius, 'none', '#3d6ea8')
    )


def cutout_image(x, y, width, height, data):
    return (
        f'<ellipse cx="{x + width // 2}" cy="{y + height - 18}" rx="{width // 3}" ry="26" fill="{BLUE}" opacity="0.22"/>'
        f'<image href="{data}" x="{x}" y="{y}" width="{width}" height="{height}" '
        'preserveAspectRatio="xMidYMax meet"/>'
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
        cutout_image(715, 55, 445, 465, HERO_PHOTO),
        label(70, 88, 'GITHUB PROFILE'),
        pill(455, 58, 175, '@mrrakib9x', BLUE),
        text(70, 190, 'MR RAKIBUL', 80, WHITE, 900),
        text(70, 274, 'KHAN', 80, WHITE, 900),
        rect(72, 298, 365, 8, 4, 'url(#accent)', 'none'),
        text(70, 352, 'RTC  \u2022  BANGLADESH', 27, LIGHT, 800, spacing=3),
        text(70, 394, "I'm Working from....", 24, MUTED, 600),
        pill(70, 428, 205, 'BANGLADESH', RED),
        pill(292, 428, 118, 'RTC', ORANGE),
        pill(427, 428, 158, 'PYTHON', BLUE),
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
        rect(60, 95, 340, 405, 30, '#081426', STROKE), cutout_image(60, 95, 340, 405, ABOUT_PHOTO),
        text(460, 150, "I'M WORKING", 56, WHITE, 900),
        text(460, 212, 'FROM....', 56, BLUE, 900),
        text(460, 258, 'MR RAKIBUL KHAN (@mrrakib9x), listed with RTC', 21, MUTED, 600),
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
        text(600, 276, 'RK', 58, WHITE, 900, anchor='middle'),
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
    stats = [
        ('02', 'PUBLIC REPOS', 'GITHUB'),
        ('00', 'FOLLOWERS', 'PROFILE'),
        ('03', 'FOLLOWING', 'PROFILE'),
    ]
    repos = [
        ('LinkToZip', 'Python', 430),
        ('mrrakib9x', 'Profile README', 310),
    ]
    card = [
        rect(105, 165, 350, 500, 26, '#0b1e3a', '#3d6ea8'),
        rect(105, 165, 350, 10, 5, RED, 'none'),
        text(135, 218, 'RK / BUILDER PASS', 17, LIGHT, 900, spacing=2),
        text(425, 218, '2026', 17, MUTED, 800, anchor='end'),
        rect(135, 238, 290, 255, 18, '#081426', STROKE), cutout_image(135, 232, 290, 262, ID_PHOTO),
        rect(135, 458, 225, 38, 19, BLUE, 'none'),
        text(247, 483, 'RTC \u2022 BANGLADESH', 15, WHITE, 900, anchor='middle', spacing=1),
        text(135, 548, 'MR RAKIBUL KHAN', 29, WHITE, 900),
        text(135, 578, '@mrrakib9x \u2022 Bangladesh', 17, MUTED, 700),
        rect(362, 552, 58, 38, 8, '#d9a441', '#8a6420'),
        rect(374, 552, 34, 38, 4, 'none', '#8a6420'),
        rect(362, 566, 58, 10, 3, 'none', '#8a6420'),
    ]
    barcode_x = 135
    for bar_width in [4, 2, 7, 3, 2, 5, 8, 2, 4, 6, 3, 2, 7, 4, 3, 6, 2, 5]:
        card.append(rect(barcode_x, 598, bar_width, 34, 1, WHITE, 'none', 0.88))
        barcode_x += bar_width + 5
    card.append(text(135, 655, 'PROFILE ID \u2022 MRK-9X', 14, MUTED, 800, spacing=2))
    card.append(text(425, 655, '2026', 14, MUTED, 800, anchor='end'))
    parts = [
        text(55, 150, 'THE HUMAN', 54, '#122a47', 900),
        text(55, 212, 'BEHIND THE', 54, '#122a47', 900),
        text(55, 274, 'CODE.', 54, '#122a47', 900),
        rect(292, 0, 36, 150, 4, '#1555c0', '#2f7bff'),
        '<text x="310" y="78" font-family="Arial, Helvetica, sans-serif" font-size="13" font-weight="800" fill="#ffffff" text-anchor="middle" letter-spacing="2" transform="rotate(90 310 78)">@mrrakib9x</text>',
        rect(278, 140, 64, 36, 9, '#9fb6cc', '#5f7892'),
        '<circle cx="310" cy="158" r="9" fill="#071426"/>',
        '<g transform="rotate(-2 280 430)">' + ''.join(card) + '</g>',
        text(520, 105, '04 / BUILDER CREDENTIALS', 17, LIGHT, 900, spacing=3),
        text(520, 168, 'REAL WORK.', 50, WHITE, 900),
        text(520, 224, 'REAL IMPACT.', 50, BLUE, 900),
        text(520, 262, 'PUBLIC SNAPSHOT', 15, MUTED, 800, spacing=2),
        text(1140, 262, '10 DEC 2026', 15, MUTED, 800, anchor='end', spacing=2),
    ]
    for index, (value, title, detail) in enumerate(stats):
        x = 520 + index * 210
        parts.append(rect(x, 282, 200, 112, 18))
        parts.append(text(x + 24, 338, value, 42, WHITE, 900))
        parts.append(text(x + 24, 366, title, 15, LIGHT, 900, spacing=1))
        parts.append(text(x + 24, 386, detail, 13, MUTED, 700, spacing=2))
    parts.append(text(520, 442, 'FEATURED REPOS', 17, WHITE, 900, spacing=2))
    parts.append(text(1140, 442, 'PUBLIC REPOSITORIES', 14, MUTED, 800, anchor='end', spacing=2))
    for index, (name, detail, bar_width) in enumerate(repos):
        y = 462 + index * 66
        parts.append(rect(520, y, 620, 54, 14))
        parts.append(rect(520, y, bar_width, 54, 14, BLUE, 'none', 0.28))
        parts.append(text(545, y + 35, name, 21, WHITE, 900))
        parts.append(text(1115, y + 35, detail, 17, MUTED, 700, anchor='end'))
    parts.append(rect(520, 598, 620, 72, 16, '#081426', BLUE))
    parts.append(text(545, 628, 'NOW', 15, LIGHT, 900, spacing=3))
    parts.append(text(545, 654, "I'm Working from.... \u2022 RTC \u2022 Bangladesh", 19, WHITE, 700))
    return base(1200, 700, ''.join(parts))


def connect():
    cards = [
        ('WEB', 'Website', 'ai.rtcai.shop'),
        ('TG', 'Telegram', '@mrrakib9x'),
        ('GH', 'GitHub', '@mrrakib9x'),
    ]
    parts = [
        label(60, 62, 'CONNECT'),
        text(60, 150, "LET'S", 66, WHITE, 900),
        text(60, 220, 'CONNECT', 66, BLUE, 900),
        cutout_image(30, 232, 400, 408, CONNECT_PHOTO),
    ]
    for index, (symbol, title, value) in enumerate(cards):
        y = 92 + index * 164
        parts.append(rect(470, y, 670, 140, 20))
        parts.append(f'<circle cx="532" cy="{y + 70}" r="32" fill="#071426" stroke="{BLUE}" stroke-width="2"/>')
        parts.append(text(532, y + 78, symbol, 19, LIGHT, 900, anchor='middle'))
        parts.append(text(592, y + 62, title, 25, WHITE, 900))
        parts.append(text(592, y + 98, value, 21, MUTED, 700))
        parts.append(text(1102, y + 82, '\u2197', 30, LIGHT, 800, anchor='middle'))
    parts.append(text(470, 608, 'MR RAKIBUL KHAN  \u2022  RTC  \u2022  BANGLADESH', 17, MUTED, 800, spacing=2))
    return base(1200, 640, ''.join(parts))


def main():
    os.makedirs('assets', exist_ok=True)
    avatar = Image.open(AVATAR_PORTRAIT).convert('RGB')
    avatar = ImageOps.fit(avatar, (800, 800), centering=(0.5, 0.35))
    avatar.save('assets/avatar.jpg', format='JPEG', quality=86, optimize=True)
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
