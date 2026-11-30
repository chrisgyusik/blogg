"""히어로 오른쪽을 꽉 채우는 가지 숲.

여러 줄기를 서로 다른 높이에서 왼쪽 바깥으로부터 뻗게 해서
위·아래·오른쪽이 잘려나가도록 영역을 넘치게 그린다.
"""
import math, random

W, H = 1000, 860
SKY, GREEN = "#00AEEF", "#49A942"
SKY_HI, SKY_LO = "#7ED3F7", "#0089CF"

DEFS = f'''<defs>
<radialGradient id="s" cx="0.34" cy="0.3" r="0.8">
  <stop stop-color="{SKY_HI}"/><stop offset="1" stop-color="{SKY_LO}"/>
</radialGradient>
<radialGradient id="g" cx="0.34" cy="0.3" r="0.8">
  <stop stop-color="#8FD98A"/><stop offset="1" stop-color="{GREEN}"/>
</radialGradient>
</defs>'''


def build(dark=False):
    rng = random.Random(20261130)
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
         f'width="{W}" height="{H}" fill="none" role="presentation">', DEFS]
    tips = []

    def fade(x):                      # 왼쪽은 본문과 겹치므로 옅게
        return min(1.0, max(0.0, (x + 150) / (W * 0.48)) ** 1.1)

    def grow(x, y, ang, length, depth, width):
        if depth == 0:
            tips.append((x, y)); return
        for d in (-1, 1):
            a = ang + d * rng.uniform(0.26, 0.50)
            nx, ny = x + math.cos(a) * length, y + math.sin(a) * length
            op = (0.14 + 0.085 * (5 - depth)) * fade(nx)
            if op > 0.012:
                p.append(f'<path d="M {x:.0f} {y:.0f} Q {(x+nx)/2:.0f} {y:.0f} {nx:.0f} {ny:.0f}" '
                         f'stroke="{SKY}" stroke-opacity="{op:.3f}" stroke-width="{width:.1f}" '
                         f'stroke-linecap="round"/>')
                p.append(f'<circle cx="{nx:.0f}" cy="{ny:.0f}" r="{1.3 + depth*0.45:.1f}" '
                         f'fill="{SKY}" fill-opacity="{min(op+0.14,0.85):.3f}"/>')
            grow(nx, ny, a, length * 0.695, depth - 1, width * 0.78)

    # 줄기 5개 — 위아래로 넘치게 배치해 잘려 보이도록
    for y0, ang, L in [(-40, 0.26, 310), (400, 0.0, 320), (860, -0.26, 310)]:
        grow(-150, y0, ang, L, 5, 5.0)

    r2 = random.Random(7)
    for x, y in tips:
        if fade(x) < 0.25:
            continue
        v = r2.random()
        if v < 0.14:
            p.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="url(#g)"/>')
        elif v < 0.40:
            p.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7.5" fill="url(#s)"/>')
    p.append("</svg>")
    return "\n".join(p)


for path in ("assets/img/tree-field.svg",):
    open(path, "w").write(build())
    print(path, f"{W}x{H}")
