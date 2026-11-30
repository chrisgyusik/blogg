"""히어로 배경 모티프 후보 3종.

모두 회사 자산에서 출발한다 — 로고의 파란 구(#7ED3F7 -> #0089CF), 브랜드 초록(#49A942).
고정 시드로 재현 가능.
"""
import math, random

W, H = 560, 440
SKY_HI, SKY_LO = "#7ED3F7", "#0089CF"
SKY, GREEN, NAVY = "#00AEEF", "#49A942", "#012B5D"

HEAD = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
        f'width="{W}" height="{H}" fill="none" role="presentation">')

SPHERE_DEF = f'''<defs>
<radialGradient id="sph" cx="0.34" cy="0.3" r="0.78">
  <stop stop-color="{SKY_HI}"/><stop offset="1" stop-color="{SKY_LO}"/>
</radialGradient>
<radialGradient id="sphG" cx="0.34" cy="0.3" r="0.78">
  <stop stop-color="#8FD98A"/><stop offset="1" stop-color="{GREEN}"/>
</radialGradient>
</defs>'''


def sphere(cx, cy, r, grad="sph", op=1.0):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{grad})" opacity="{op:.2f}"/>'


# ── A. 구 ────────────────────────────────────────────────────────────────────
def motif_sphere():
    p = [HEAD, SPHERE_DEF]
    # 궤도
    for rr, op in [(205, 0.22), (268, 0.13)]:
        p.append(f'<circle cx="398" cy="222" r="{rr}" stroke="{SKY}" '
                 f'stroke-opacity="{op}" stroke-width="1.3"/>')
    p.append(f'<path d="M 150 300 A 265 265 0 0 1 300 55" stroke="{GREEN}" '
             f'stroke-opacity="0.45" stroke-width="2.2" stroke-linecap="round"/>')
    p.append(sphere(398, 222, 128))
    p.append(sphere(193, 120, 15, "sphG", 0.95))
    p.append(sphere(170, 318, 9, "sph", 0.8))
    p.append(sphere(505, 72, 7, "sph", 0.6))
    p.append("</svg>")
    return "\n".join(p)


# ── B. 나무 가지 (namu = 나무) ───────────────────────────────────────────────
def motif_tree():
    rng = random.Random(20261130)
    p = [HEAD, SPHERE_DEF]
    tips = []

    def grow(x, y, ang, length, depth, width):
        if depth == 0:
            tips.append((x, y))
            return
        for d in (-1, 1):
            a = ang + d * rng.uniform(0.28, 0.52)
            nx = x + math.cos(a) * length
            ny = y + math.sin(a) * length
            op = 0.14 + 0.1 * (5 - depth)
            p.append(f'<path d="M {x:.1f} {y:.1f} Q {(x+nx)/2:.1f} {y:.1f} {nx:.1f} {ny:.1f}" '
                     f'stroke="{SKY}" stroke-opacity="{op:.2f}" stroke-width="{width:.1f}" '
                     f'stroke-linecap="round"/>')
            p.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="{1.4 + depth*0.5:.1f}" '
                     f'fill="{SKY}" fill-opacity="{op + 0.12:.2f}"/>')
            grow(nx, ny, a, length * 0.72, depth - 1, width * 0.74)

    grow(-30, 220, 0.0, 132, 5, 4.6)
    rng2 = random.Random(7)
    for i, (x, y) in enumerate(tips):
        if x < 180:
            continue
        r = rng2.random()
        if r < 0.10:
            p.append(sphere(x, y, 9.5, "sphG"))
        elif r < 0.30:
            p.append(sphere(x, y, 7.5, "sph"))
    p.append("</svg>")
    return "\n".join(p)


# ── C. DeiNoN 파이프라인 ─────────────────────────────────────────────────────
def motif_pipeline():
    p = [HEAD, SPHERE_DEF]
    boxes = [(60, 60), (210, 60), (360, 60),
             (135, 160), (285, 160), (435, 160),
             (60, 260), (210, 260), (360, 260)]
    bw, bh = 112, 44
    lit = {1, 4, 5, 7}
    for i, (x, y) in enumerate(boxes):
        on = i in lit
        p.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10" '
                 f'stroke="{SKY if on else SKY}" stroke-opacity="{0.55 if on else 0.18}" '
                 f'stroke-width="{1.8 if on else 1.3}" '
                 f'fill="{SKY}" fill-opacity="{0.07 if on else 0.0}"/>')
    arrows = [(1, 4), (4, 5), (5, 7)]
    for a, b in arrows:
        ax, ay = boxes[a][0] + bw / 2, boxes[a][1] + bh
        bx, by = boxes[b][0] + bw / 2, boxes[b][1]
        p.append(f'<path d="M {ax} {ay} C {ax} {(ay+by)/2} {bx} {(ay+by)/2} {bx} {by}" '
                 f'stroke="{GREEN}" stroke-opacity="0.5" stroke-width="2" fill="none"/>')
    p.append(sphere(495, 318, 34))
    p.append(sphere(455, 372, 12, "sphG", 0.9))
    p.append("</svg>")
    return "\n".join(p)


for name, fn in [("motif-a-sphere", motif_sphere),
                 ("motif-b-tree", motif_tree),
                 ("motif-c-pipeline", motif_pipeline)]:
    path = f"assets/img/{name}.svg"
    with open(path, "w") as fh:
        fh.write(fn())
    print(path)
