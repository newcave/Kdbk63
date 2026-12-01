"""Illustrated member avatars (generic characters drawn from chat vibes, not likenesses)."""
import html

SKIN = "#f6cfad"
INK = "#2b2b2b"

def hair(style, color):
    if style == "short":
        return f'<path d="M60 90 C56 56 84 44 104 46 C130 48 146 66 140 90 C136 78 126 70 100 70 C80 70 66 76 60 90 Z" fill="{color}"/>'
    if style == "side":
        return f'<path d="M60 90 C56 56 84 44 104 46 C130 48 146 66 140 90 C136 80 128 72 112 70 C104 76 86 78 72 76 C66 80 62 84 60 90 Z" fill="{color}"/>'
    if style == "spiky":
        return f'<path d="M60 88 L64 60 L74 70 L80 50 L92 64 L100 44 L110 62 L122 48 L126 68 L138 58 L140 88 C132 76 118 70 100 70 C82 70 68 76 60 88 Z" fill="{color}"/>'
    if style == "long":
        return (f'<path d="M56 150 C46 110 50 60 100 50 C150 60 154 110 144 150 L132 150 C138 120 136 96 128 84 C112 78 88 78 72 84 C64 96 62 120 68 150 Z" fill="{color}"/>'
                f'<path d="M62 86 C70 60 130 60 138 86 C120 74 80 74 62 86 Z" fill="{color}"/>')
    if style == "bob":
        return (f'<path d="M56 118 C50 70 74 50 100 50 C126 50 150 70 144 118 L132 118 C134 98 130 86 124 80 C108 74 92 74 76 80 C70 86 66 98 68 118 Z" fill="{color}"/>'
                f'<path d="M64 84 C76 64 124 64 136 84 C118 74 82 74 64 84 Z" fill="{color}"/>')
    if style == "pony":
        return (f'<path d="M60 92 C56 58 80 48 100 48 C124 48 146 60 140 92 C132 76 118 70 100 70 C82 70 68 76 60 92 Z" fill="{color}"/>'
                f'<path d="M136 70 C162 74 166 110 150 128 C152 106 146 88 134 82 Z" fill="{color}"/>')
    if style == "beanie":
        return (f'<path d="M58 88 C56 52 80 40 100 40 C120 40 144 52 142 88 Z" fill="{color}"/>'
                f'<rect x="56" y="78" width="88" height="14" rx="7" fill="#ffffff" opacity="0.85"/>'
                f'<circle cx="100" cy="38" r="9" fill="#ffffff"/>')
    return ""

def face(expr, glasses):
    s = ""
    if expr == "smile":
        s += f'<circle cx="85" cy="96" r="4.5" fill="{INK}"/><circle cx="115" cy="96" r="4.5" fill="{INK}"/>'
        s += f'<path d="M89 114 Q100 124 111 114" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    elif expr == "grin":
        s += f'<path d="M79 97 Q85 90 91 97" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><path d="M109 97 Q115 90 121 97" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        s += f'<path d="M86 111 Q100 128 114 111 Z" fill="#ffffff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    elif expr == "wink":
        s += f'<circle cx="85" cy="96" r="4.5" fill="{INK}"/><path d="M109 97 Q115 91 121 97" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        s += f'<path d="M89 114 Q100 124 111 114" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    elif expr == "calm":
        s += f'<path d="M79 97 L91 97" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><path d="M109 97 L121 97" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        s += f'<path d="M92 116 Q100 120 108 116" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    elif expr == "tipsy":
        s += f'<path d="M79 97 Q85 91 91 97" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><path d="M109 97 Q115 91 121 97" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        s += '<ellipse cx="76" cy="110" rx="9" ry="6" fill="#f47230" opacity="0.45"/><ellipse cx="124" cy="110" rx="9" ry="6" fill="#f47230" opacity="0.45"/>'
        s += f'<path d="M90 116 Q100 124 110 116" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    elif expr == "tired":
        s += f'<circle cx="85" cy="97" r="4.5" fill="{INK}"/><circle cx="115" cy="97" r="4.5" fill="{INK}"/>'
        s += f'<path d="M77 86 L92 84" stroke="{INK}" stroke-width="3" stroke-linecap="round"/><path d="M108 84 L123 86" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
        s += f'<path d="M92 116 Q100 112 108 116" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
    if glasses:
        s += (f'<rect x="73" y="88" width="24" height="17" rx="6" fill="none" stroke="{INK}" stroke-width="3"/>'
              f'<rect x="103" y="88" width="24" height="17" rx="6" fill="none" stroke="{INK}" stroke-width="3"/>'
              f'<line x1="97" y1="95" x2="103" y2="95" stroke="{INK}" stroke-width="3"/>')
    return s

def body(color, collar="#ffffff"):
    return (f'<path d="M26 200 C28 158 56 140 100 138 C144 140 172 158 174 200 Z" fill="{color}"/>'
            f'<path d="M86 139 L100 160 L114 139 Z" fill="{collar}"/>'
            f'<rect x="90" y="118" width="20" height="24" rx="8" fill="#f0c4a0"/>'
            f'<circle cx="100" cy="92" r="40" fill="{SKIN}"/>')

def prop(kind):
    if kind == "stetho_beer":
        return ('<path d="M78 142 C70 170 84 186 100 186" fill="none" stroke="#5b5b5b" stroke-width="4" stroke-linecap="round"/><circle cx="102" cy="186" r="6" fill="#8a8a8a"/>'
                '<g transform="translate(140 136) rotate(-12)"><rect x="0" y="0" width="28" height="36" rx="5" fill="#ffd27a" stroke="#b08a3a" stroke-width="2.5"/>'
                '<path d="M-2 2 C4 -8 24 -8 30 2 Z" fill="#fff" stroke="#d9d4ce" stroke-width="2"/><path d="M28 9 C40 9 40 27 28 27" fill="none" stroke="#b08a3a" stroke-width="4"/></g>')
    if kind == "magnifier":
        return ('<g transform="translate(134 128)"><circle cx="18" cy="18" r="16" fill="#e8f4ff" stroke="#2b2b2b" stroke-width="5"/>'
                '<line x1="30" y1="30" x2="46" y2="48" stroke="#2b2b2b" stroke-width="7" stroke-linecap="round"/></g>')
    if kind == "bubble_dots":
        return ('<g transform="translate(128 30)"><rect x="0" y="0" width="58" height="34" rx="17" fill="#ffffff" stroke="#c9c1b8" stroke-width="2.5"/>'
                '<circle cx="17" cy="17" r="4" fill="#666"/><circle cx="29" cy="17" r="4" fill="#666"/><circle cx="41" cy="17" r="4" fill="#666"/></g>')
    if kind == "medal":
        return ('<path d="M88 140 L96 168 M112 140 L104 168" stroke="#257de0" stroke-width="6"/>'
                '<circle cx="100" cy="176" r="14" fill="#f2c14e" stroke="#b08a3a" stroke-width="3"/>'
                '<text x="100" y="182" text-anchor="middle" font-size="15" font-weight="900" fill="#7a5a12" font-family="Noto Sans CJK KR">1</text>')
    if kind == "emoticon":
        return ('<g transform="translate(124 26)"><rect x="0" y="0" width="66" height="36" rx="18" fill="#fff3b0" stroke="#e0c24a" stroke-width="2.5"/>'
                '<text x="33" y="25" text-anchor="middle" font-size="18" font-weight="900" fill="#7a5a12" font-family="Noto Sans CJK KR">(꺄)</text></g>')
    if kind == "calendar_ok":
        return ('<g transform="translate(132 134)"><rect x="0" y="0" width="44" height="42" rx="6" fill="#ffffff" stroke="#00b894" stroke-width="3"/>'
                '<rect x="0" y="0" width="44" height="12" rx="4" fill="#00b894"/>'
                '<path d="M11 27 L19 35 L33 19" fill="none" stroke="#00b894" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>')
    if kind == "plus_one":
        return ('<g transform="translate(134 130)"><circle cx="22" cy="22" r="22" fill="#6a4ce2"/>'
                '<text x="22" y="30" text-anchor="middle" font-size="22" font-weight="900" fill="#fff" font-family="Noto Sans CJK KR">+1</text></g>')
    if kind == "clipboard_wine":
        return ('<g transform="translate(20 136)"><rect x="0" y="0" width="40" height="50" rx="5" fill="#ffffff" stroke="#8796ad" stroke-width="3"/>'
                '<rect x="12" y="-5" width="16" height="10" rx="3" fill="#8796ad"/>'
                '<path d="M8 18 L13 23 L21 14" fill="none" stroke="#00b894" stroke-width="3.5" stroke-linecap="round"/><line x1="24" y1="19" x2="34" y2="19" stroke="#8796ad" stroke-width="3"/>'
                '<path d="M8 34 L13 39 L21 30" fill="none" stroke="#00b894" stroke-width="3.5" stroke-linecap="round"/><line x1="24" y1="35" x2="34" y2="35" stroke="#8796ad" stroke-width="3"/></g>'
                '<g transform="translate(146 120)"><rect x="8" y="0" width="12" height="18" fill="#5b1a2a"/><path d="M4 18 L24 18 L26 30 L26 70 L2 70 L2 30 Z" fill="#7a2338"/>'
                '<rect x="5" y="40" width="18" height="16" fill="#f3e2c4"/></g>')
    if kind == "maple_moon":
        return ('<g transform="translate(140 26)"><path d="M22 2 A18 18 0 1 0 38 30 A14 14 0 1 1 22 2 Z" fill="#f2c14e"/></g>'
                '<g transform="translate(130 140)"><path d="M20 0 L24 12 L34 8 L30 20 L40 24 L28 30 L30 40 L20 34 L10 40 L12 30 L0 24 L10 20 L6 8 L16 12 Z" fill="#ec4647"/>'
                '<line x1="20" y1="34" x2="20" y2="48" stroke="#ec4647" stroke-width="4"/></g>')
    if kind == "sparkle":
        return ('<g transform="translate(140 30)" fill="#f2a600"><path d="M16 0 L20 12 L32 16 L20 20 L16 32 L12 20 L0 16 L12 12 Z"/>'
                '<path d="M38 26 L40 32 L46 34 L40 36 L38 42 L36 36 L30 34 L36 32 Z"/></g>'
                '<g transform="translate(138 140)"><rect x="0" y="0" width="40" height="30" rx="8" fill="#ffffff" stroke="#f2a600" stroke-width="3"/>'
                '<text x="20" y="22" text-anchor="middle" font-size="18" font-weight="900" fill="#b37a00" font-family="Noto Sans CJK KR">금</text></g>')
    if kind == "laptop_alert":
        return ('<g transform="translate(18 150)"><rect x="0" y="0" width="58" height="38" rx="4" fill="#cfd8e6" stroke="#8796ad" stroke-width="2.5"/>'
                '<text x="29" y="26" text-anchor="middle" font-size="16" font-weight="900" fill="#257de0" font-family="Noto Sans CJK KR">AI</text>'
                '<rect x="-6" y="38" width="70" height="7" rx="3" fill="#8796ad"/></g>'
                '<g transform="translate(140 46)"><circle cx="16" cy="16" r="16" fill="#ec4647"/>'
                '<text x="16" y="23" text-anchor="middle" font-size="20" font-weight="900" fill="#fff" font-family="Noto Sans CJK KR">!</text></g>')
    if kind == "heart_smile":
        return ('<g transform="translate(134 132)"><path d="M22 40 C-6 20 4 0 22 12 C40 0 50 20 22 40 Z" fill="#ee7fac"/></g>')
    if kind == "mic":
        return ('<g transform="translate(140 120) rotate(20)"><rect x="6" y="0" width="22" height="30" rx="11" fill="#5b5b5b"/>'
                '<rect x="13" y="30" width="8" height="34" rx="3" fill="#2b2b2b"/></g>')
    return ""

def avatar(m, idx, size=150):
    return (f'<svg viewBox="0 0 200 200" width="{size}" height="{size}" aria-label="{html.escape(m["alt"])}">'
            f'<clipPath id="cl{idx}"><circle cx="100" cy="100" r="100"/></clipPath>'
            f'<circle cx="100" cy="100" r="100" fill="{m["bg"]}"/>'
            f'<g clip-path="url(#cl{idx})">{body(m["outfit"], m.get("collar", "#ffffff"))}{hair(m["hair"], m["hair_c"])}{face(m["expr"], m.get("glasses", False))}{prop(m["prop"])}</g>'
            '</svg>')


PARAMS = {'jh': {'bg': '#fde6da', 'outfit': '#f47230', 'hair': 'spiky', 'hair_c': '#2b2b2b', 'expr': 'grin', 'prop': 'magnifier', 'alt': '돋보기 든 활짝 웃는 캐릭터'}, 'hj': {'bg': '#fde6da', 'outfit': '#ffffff', 'collar': '#f47230', 'hair': 'short', 'hair_c': '#2b2b2b', 'expr': 'tipsy', 'glasses': True, 'prop': 'stetho_beer', 'alt': '가운 입고 잔 든 안경 캐릭터'}, 'sy': {'bg': '#fbe3ee', 'outfit': '#ee7fac', 'hair': 'bob', 'hair_c': '#4a2f25', 'expr': 'wink', 'prop': 'heart_smile', 'alt': '단발에 윙크하는 캐릭터'}, 'so': {'bg': '#dde9f9', 'outfit': '#257de0', 'hair': 'pony', 'hair_c': '#2b2b2b', 'expr': 'smile', 'prop': 'medal', 'alt': '포니테일에 메달 건 캐릭터'}, 'dw': {'bg': '#fff4cc', 'outfit': '#f2a600', 'hair': 'side', 'hair_c': '#3a2f2a', 'expr': 'grin', 'prop': 'emoticon', 'alt': '이모티콘 말풍선 띄운 캐릭터'}, 'ag': {'bg': '#dcf3ec', 'outfit': '#00b894', 'hair': 'long', 'hair_c': '#3a2a20', 'expr': 'smile', 'prop': 'calendar_ok', 'alt': '긴 머리에 체크 달력 든 캐릭터'}, 'kw': {'bg': '#e6e1f6', 'outfit': '#6a4ce2', 'hair': 'short', 'hair_c': '#2b2b2b', 'expr': 'smile', 'prop': 'plus_one', 'alt': '+1 배지 든 캐릭터'}, 'ky': {'bg': '#e8edf4', 'outfit': '#3b4890', 'hair': 'side', 'hair_c': '#2b2b2b', 'expr': 'smile', 'glasses': True, 'prop': 'clipboard_wine', 'alt': '체크리스트와 와인병 든 캐릭터'}, 'jo': {'bg': '#fde4e4', 'outfit': '#ec4647', 'hair': 'beanie', 'hair_c': '#ec4647', 'expr': 'smile', 'prop': 'maple_moon', 'alt': '비니에 단풍잎과 달 캐릭터'}, 'dy': {'bg': '#eeeae4', 'outfit': '#8a7f73', 'hair': 'short', 'hair_c': '#3a2f2a', 'expr': 'calm', 'prop': 'bubble_dots', 'alt': '말줄임표 말풍선 띄운 차분한 캐릭터'}, 'jd': {'bg': '#fff1d6', 'outfit': '#b37a00', 'hair': 'side', 'hair_c': '#2b2b2b', 'expr': 'wink', 'glasses': True, 'prop': 'sparkle', 'alt': '반짝이와 금 배지 캐릭터'}, 'sh': {'bg': '#dde9f9', 'outfit': '#2f3b52', 'hair': 'side', 'hair_c': '#3a2f2a', 'expr': 'tired', 'prop': 'laptop_alert', 'alt': 'AI 노트북과 호출 알림 캐릭터'}}


def svg_for(member_id, size=150, uid=None):
    return avatar(PARAMS[member_id], uid or member_id, size)
