# Rolster Technology Colors SCSS
# v1.10.0
# @license MIT
# Author: Rolster Developers
# Created: 20/Nov/2026
# Updated: 24/Dic/2026

import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / 'scss' / 'foundations' / 'colors.scss'
ROLES = ROOT / 'scss' / 'foundations' / 'themes.scss'

CONTRAST = 4.5
CONTRAST_GRAPHIC = 3

PAIRS = [
    ('on-main', 'main', CONTRAST),
    ('on-main', 'main-hover', CONTRAST_GRAPHIC),
    ('on-main', 'main-pressed', CONTRAST_GRAPHIC),
    ('on-container', 'container', CONTRAST),
    ('on-container', 'container-hover', CONTRAST_GRAPHIC),
    ('on-container', 'container-pressed', CONTRAST_GRAPHIC),
]

SURFACE_LEVELS = {
    'medium': {
        'light': {'on-surface-variant': 20},
        'dark': {'on-surface-variant': 90},
    },
    'high': {
        'light': {'on-surface': 0, 'on-surface-variant': 0},
        'dark': {'on-surface': 100, 'on-surface-variant': 100},
    },
}

LEVEL_MINIMUMS = {
    'standard': (CONTRAST, CONTRAST_GRAPHIC),
    'medium': (CONTRAST, CONTRAST_GRAPHIC),
    'high': (7, CONTRAST),
}

FIXED_PAIRS = [
    ('on-fixed', 'fixed', CONTRAST),
    ('on-fixed', 'fixed-dim', CONTRAST),
    ('on-fixed-variant', 'fixed', CONTRAST),
    ('on-fixed-variant', 'fixed-dim', CONTRAST),
]

STATE_HOVER = 0.08
STATE_PRESSED = 0.10

LAYERS = {
    'main-hover': ('on-main', 'main', STATE_HOVER),
    'main-pressed': ('on-main', 'main', STATE_PRESSED),
    'container-hover': ('on-container', 'container', STATE_HOVER),
    'container-pressed': ('on-container', 'container', STATE_PRESSED),
}

STEPS = [950, 900, 800, 700, 600, 500, 400, 300, 200, 100, 50]

LADDER = [
    0.271863, 0.392395, 0.443443, 0.511686, 0.597811, 0.676147,
    0.747710, 0.824965, 0.895499, 0.945721, 0.975624,
]

CHROMA = [
    0.424484, 0.607330, 0.726239, 0.867423, 0.994674, 1.000000,
    0.876628, 0.661196, 0.414569, 0.217046, 0.091128,
]

APP = {
    'light': [
        '#041425', '#0d1c2d', '#233144', '#3a485b', '#535f72', '#6b7586',
        '#89919e', '#c3c7cd', '#e1e2e5', '#f3f3f4', '#ffffff',
    ],
    'dim': [
        '#ffffff', '#f3f3f4', '#e7e8ea', '#d8dade', '#c3c7cd', '#8f96a3',
        '#6e7888', '#4e5a6e', '#3a485b', '#283648', '#1a293b',
    ],
    'dark': [
        '#ffffff', '#f3f3f4', '#e7e8ea', '#d8dade', '#c3c7cd', '#89919e',
        '#606b7d', '#3a485b', '#283648', '#122032', '#041425',
    ],
}

PRIMARY = '#1780e0'
SCHEME_STEP = 600
SCHEME_VARIANT = 'tonal-spot'

VARIANTS = {
    'tonal-spot': {'primary': 1.0, 'secondary': (0.4, 0), 'tertiary': (0.7, 60)},
    'vibrant': {'primary': 1.25, 'secondary': (0.6, 15), 'tertiary': (0.85, 30)},
    'expressive': {'primary': 1.0, 'secondary': (0.55, 90), 'tertiary': (0.75, 180)},
    'neutral': {'primary': 0.35, 'secondary': (0.2, 0), 'tertiary': (0.45, 60)},
    'monochrome': {'primary': 0.0, 'secondary': (0.0, 0), 'tertiary': (0.0, 0)},
    'fidelity': {'primary': 1.0, 'secondary': (0.5, 0), 'tertiary': (1.0, 180)},
}

SURFACE_HUE = 270
SURFACE_CHROMA = 13.3

SURFACES = {
    'light': {
        'surface': 98, 'surface-dim': 87, 'surface-bright': 98,
        'surface-container-lowest': 100, 'surface-container-low': 96,
        'surface-container': 94, 'surface-container-high': 92,
        'surface-container-highest': 90,
        'on-surface': 10, 'on-surface-variant': 30,
        'inverse-surface': 20, 'inverse-on-surface': 95,
    },
    'dark': {
        'surface': 6, 'surface-dim': 6, 'surface-bright': 24,
        'surface-container-lowest': 4, 'surface-container-low': 10,
        'surface-container': 12, 'surface-container-high': 17,
        'surface-container-highest': 22,
        'on-surface': 90, 'on-surface-variant': 80,
        'inverse-surface': 90, 'inverse-on-surface': 20,
    },
    'dim': {
        'surface': 16, 'surface-dim': 16, 'surface-bright': 34,
        'surface-container-lowest': 14, 'surface-container-low': 20,
        'surface-container': 22, 'surface-container-high': 27,
        'surface-container-highest': 32,
        'on-surface': 90, 'on-surface-variant': 80,
        'inverse-surface': 90, 'inverse-on-surface': 20,
    },
}

SURFACE_PAIRS = [
    ('on-surface', 'surface'), ('on-surface', 'surface-dim'), ('on-surface', 'surface-bright'),
    ('on-surface', 'surface-container-lowest'), ('on-surface', 'surface-container-low'),
    ('on-surface', 'surface-container'), ('on-surface', 'surface-container-high'),
    ('on-surface', 'surface-container-highest'),
    ('on-surface-variant', 'surface'), ('on-surface-variant', 'surface-container-highest'),
    ('inverse-on-surface', 'inverse-surface'),
]

THEMES = [
    ('standard', APP['light']),
    ('primary', PRIMARY),
    ('secondary', 'scheme'),
    ('tertiary', 'scheme'),
    ('success', '#07a287'),
    ('info', '#06b6f1'),
    ('warning', '#fca549'),
    ('danger', '#f43c3c'),
    ('berry', '#c026d3'),
    ('ross', '#ff4b6e'),
    ('hope', '#65a30d'),
    ('mountains', [
        '#1b231e', '#222b25', '#303b34', '#425047', '#54695c', '#6c8375',
        '#90a898', '#b8cdbf', '#d9e7de', '#edf5f0', '#f8fdfa',
    ]),
    ('amaizing', '#eab308'),
    ('purple', '#5552d9'),
    ('amber', '#ef6f20'),
    ('smartness', '#b67959'),
    ('obsidian', [
        '#23201a', '#2d281e', '#3e372b', '#544b3b', '#6e624c', '#897b61',
        '#ae9f82', '#d2c5ae', '#eae2d3', '#f6f2ea', '#fefcf7',
    ]),
    ('neutral', [
        '#1e1e31', '#26263c', '#35354e', '#494964', '#60607d', '#797a95',
        '#9d9eb7', '#c4c5d8', '#e1e2ee', '#f1f2f8', '#fbfbff',
    ]),
]


def linear(channel: float) -> float:
    if channel <= 0.04045:
        return channel / 12.92

    return ((channel + 0.055) / 1.055) ** 2.4


def encoded(channel: float) -> float:
    if channel <= 0.0031308:
        return 12.92 * channel

    return 1.055 * channel ** (1 / 2.4) - 0.055


def to_oklch(color: str) -> tuple[float, float, float]:
    r, g, b = (linear(int(color[i:i + 2], 16) / 255) for i in (1, 3, 5))

    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)

    lightness = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    b = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s

    return lightness, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def to_rgb(lightness: float, chroma: float, hue: float) -> tuple[float, float, float]:
    a = chroma * math.cos(math.radians(hue))
    b = chroma * math.sin(math.radians(hue))

    l = (lightness + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (lightness - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (lightness - 0.0894841775 * a - 1.2914855480 * b) ** 3

    return (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )


def in_gamut(rgb: tuple[float, float, float]) -> bool:
    return all(-0.0005 <= channel <= 1.0005 for channel in rgb)


def to_hex(lightness: float, chroma: float, hue: float) -> str:
    if not in_gamut(to_rgb(lightness, chroma, hue)):
        low, high = 0.0, chroma

        for _ in range(30):
            middle = (low + high) / 2

            if in_gamut(to_rgb(lightness, middle, hue)):
                low = middle
            else:
                high = middle

        chroma = low

    rgb = (encoded(max(0.0, min(1.0, channel))) for channel in to_rgb(lightness, chroma, hue))

    return '#%02x%02x%02x' % tuple(max(0, min(255, round(channel * 255))) for channel in rgb)


def lab_to_rgb(tone: float, chroma: float, hue: float) -> tuple[float, float, float]:
    a = chroma * math.cos(math.radians(hue))
    b = chroma * math.sin(math.radians(hue))

    fy = (tone + 16) / 116
    fx = fy + a / 500
    fz = fy - b / 200

    def inverse(value: float) -> float:
        return value ** 3 if value ** 3 > 0.008856 else (value - 16 / 116) / 7.787

    x, y, z = inverse(fx) * 0.95047, inverse(fy), inverse(fz) * 1.08883

    return (
        3.2404542 * x - 1.5371385 * y - 0.4985314 * z,
        -0.9692660 * x + 1.8760108 * y + 0.0415560 * z,
        0.0556434 * x - 0.2040259 * y + 1.0572252 * z,
    )


def tone_to_hex(tone: float) -> str:
    if tone >= 100:
        return '#ffffff'

    chroma = 0.0 if tone >= 97 else SURFACE_CHROMA if tone <= 35 else SURFACE_CHROMA * (97 - tone) / 62

    while chroma > 0 and not in_gamut(lab_to_rgb(tone, chroma, SURFACE_HUE)):
        chroma -= 0.25

    rgb = (encoded(max(0.0, min(1.0, channel))) for channel in lab_to_rgb(tone, chroma, SURFACE_HUE))

    return '#%02x%02x%02x' % tuple(max(0, min(255, round(channel * 255))) for channel in rgb)


def surface_block(mode: str, indent: str) -> list[str]:
    lines = []

    for role, tone in SURFACES[mode].items():
        lines.append(f'{indent}--rls-{role}: {tone_to_hex(tone)};')
        lines.append('')

    return lines


def level_block(roles: dict[str, int], indent: str) -> list[str]:
    lines = []

    for role, tone in roles.items():
        lines.append(f'{indent}--rls-{role}: {tone_to_hex(tone)};')
        lines.append('')

    return lines


def ramp(base: str) -> tuple[int, list[str]]:
    lightness, chroma, hue = to_oklch(base)
    anchor = min(range(len(STEPS)), key=lambda i: abs(LADDER[i] - lightness))

    colors = [
        base.lower() if i == anchor else to_hex(LADDER[i], chroma * CHROMA[i] / CHROMA[anchor], hue)
        for i in range(len(STEPS))
    ]

    return STEPS[anchor], colors


def scale_chroma(color: str, factor: float) -> str:
    lightness, chroma, hue = to_oklch(color)

    return to_hex(lightness, chroma * factor, hue)


def primary() -> str:
    factor = VARIANTS[SCHEME_VARIANT]['primary']

    return PRIMARY if factor == 1.0 else scale_chroma(PRIMARY, factor)


def scheme(name: str) -> str:
    source = dict(zip(STEPS, ramp(primary())[1]))[SCHEME_STEP]
    lightness, chroma, hue = to_oklch(source)
    factor, rotation = VARIANTS[SCHEME_VARIANT][name]

    return to_hex(lightness, chroma * factor, (hue + rotation) % 360)


def base_of(name: str, source) -> str:
    if name == 'primary':
        return primary()

    return scheme(name) if source == 'scheme' else source


def app_block(mode: str, indent: str) -> list[str]:
    lines = []

    for step, color in zip(STEPS, APP[mode]):
        lines.append(f'{indent}--rls-app-color-{step:03d}: var(--rls-project-color-{step:03d}, {color});')
        lines.append('')

    return lines


def theme_block(name: str, colors: list[str]) -> list[str]:
    lines = ['  @include helpers.rolster-theme(', f"    '{name}',"]

    for i, color in enumerate(colors):
        lines.append(f'    {color}' + (',' if i < len(colors) - 1 else ''))

    lines += ['  );', '']

    return lines


def render(header: list[str]) -> str:
    lines = header + ['', "@use 'helpers' as helpers;", '', 'body {']
    lines += app_block('light', '  ')
    lines += surface_block('light', '  ')

    for name, source in THEMES:
        colors = source if isinstance(source, list) else ramp(base_of(name, source))[1]
        lines += theme_block(name, colors)

    for mode in ('dim', 'dark'):
        lines += [f"  &[app-theme='{mode}'] {{"]
        lines += app_block(mode, '    ')
        lines += surface_block(mode, '    ')
        lines[-1:] = ['  }', '']

    for level, bases in SURFACE_LEVELS.items():
        lines += [f"  &[app-contrast='{level}'] {{"]
        lines += level_block(bases['light'], '    ')
        lines += ["    &[app-theme='dark'],", "    &[app-theme='dim'] {"]
        lines += level_block(bases['dark'], '      ')
        lines[-1:] = ['    }', '  }', '']

    lines[-1:] = ['}']

    return '\n'.join(lines) + '\n'


def luminance(color: str) -> float:
    r, g, b = (linear(int(color[i:i + 2], 16) / 255) for i in (1, 3, 5))

    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def mix(front: str, back: str, amount: float) -> str:
    channels = (
        round(int(front[i:i + 2], 16) * amount + int(back[i:i + 2], 16) * (1 - amount))
        for i in (1, 3, 5)
    )

    return '#%02x%02x%02x' % tuple(channels)


def contrast(first: str, second: str) -> float:
    low, high = sorted((luminance(first), luminance(second)))

    return (high + 0.05) / (low + 0.05)


def theme_roles(mode: str) -> dict[str, int]:
    block = re.search(
        rf'@mixin rolster-theme-{mode}\(\$theme\) \{{\n(.*?)\n\}}',
        ROLES.read_text(),
        re.DOTALL,
    ).group(1)

    roles = theme_roles('dark') if mode == 'dim' else {}

    for role, step in re.findall(
        r'--rls-theme-([a-z-]+):\s*var\(--rls-#\{\$theme\}-color-(\d+)\)', block
    ):
        roles[role] = int(step)

    return roles


def contrast_roles() -> dict[str, dict[str, dict[str, int]]]:
    block = re.search(
        r'\$rolster-contrast-roles: \((.*?)\n\);',
        ROLES.read_text(),
        re.DOTALL,
    ).group(1)

    levels = {}

    for level in ('medium', 'high'):
        section = block[block.index(f"'{level}'"):]
        levels[level] = {}

        for base in ('light', 'dark'):
            inner = section[section.index(f"'{base}'"):]
            inner = inner[:inner.index(')')]
            levels[level][base] = {
                role: int(step)
                for role, step in re.findall(r"'([a-z-]+)': '(\d+)'", inner)
                if role != 'gradient'
            }

    return levels


def fixed_roles() -> dict[str, int]:
    block = re.search(
        r'@mixin rolster-theme\(\$theme\) \{\n(.*?)\n\}',
        ROLES.read_text(),
        re.DOTALL,
    ).group(1)

    return {
        role: int(step)
        for role, step in re.findall(
            r'--rls-theme-([a-z-]+): var\(--rls-#\{\$theme\}-color-(\d+)\)', block
        )
        if 'fixed' in role
    }


def contrast_failures() -> list[str]:
    failures = []
    fixed = fixed_roles()
    levels = contrast_roles()

    for name, source in THEMES:
        colors = dict(zip(STEPS, source if isinstance(source, list) else ramp(base_of(name, source))[1]))

        for front, back, minimum in FIXED_PAIRS:
            value = contrast(colors[fixed[front]], colors[fixed[back]])

            if value < minimum:
                failures.append(f'{"fixed":<6}{name:<12}{front} on {back}: {value:.2f}, minimum {minimum}')

    for level, (text, graphic) in LEVEL_MINIMUMS.items():
        for mode in ('light', 'dim', 'dark'):
            base = 'light' if mode == 'light' else 'dark'
            roles = theme_roles(mode)
            surfaces = dict(SURFACES[mode])

            if level != 'standard':
                roles.update(levels[level][base])
                surfaces.update(SURFACE_LEVELS[level][base])

            label = mode if level == 'standard' else f'{mode}/{level}'
            pairs = [
                (front, back, None, text if minimum == CONTRAST else graphic)
                for front, back, minimum in PAIRS
            ]
            pairs.append(('main', 'app-color-050', APP[mode][-1], text))
            pairs.append(('accent', 'app-color-050', APP[mode][-1], graphic))

            surfaces = {role: tone_to_hex(tone) for role, tone in surfaces.items()}

            for front, back in SURFACE_PAIRS:
                value = contrast(surfaces[front], surfaces[back])

                if value < text:
                    failures.append(f'{label:<12}{"surfaces":<12}{front} on {back}: {value:.2f}, minimum {text}')

            for name, source in THEMES:
                colors = dict(zip(STEPS, source if isinstance(source, list) else ramp(base_of(name, source))[1]))

                resolved = {role: colors[step] for role, step in roles.items()}

                for layer, (front, back, amount) in LAYERS.items():
                    resolved[layer] = mix(resolved[front], resolved[back], amount)

                for front, back, surface, minimum in pairs:
                    value = contrast(resolved[front], surface or resolved[back])

                    if value < minimum:
                        failures.append(f'{label:<12}{name:<12}{front} on {back}: {value:.2f}, minimum {minimum}')

    return failures


def main() -> None:
    header = TARGET.read_text().splitlines()[:6]
    content = render(header)

    for name, source in THEMES:
        if isinstance(source, str):
            base = base_of(name, source)
            anchor, _ = ramp(base)
            print(f'{name:<12}{base}  anchor {anchor}' + ('  from primary' if source == 'scheme' else ''))

    if '--check' in sys.argv:
        if TARGET.read_text() != content:
            print(f'{TARGET.relative_to(ROOT)} is out of date')
            sys.exit(1)

        failures = contrast_failures()

        if failures:
            print('Role pairs below their minimum contrast:')
            print('\n'.join(failures))
            sys.exit(1)

        print(f'{TARGET.relative_to(ROOT)} is up to date')
        print('Every role pair reaches its minimum contrast')
        return

    TARGET.write_text(content)
    print(f'{TARGET.relative_to(ROOT)} written')


if __name__ == '__main__':
    main()
