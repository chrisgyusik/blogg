"""반복해서 깔 수 있는 점 격자 타일.

화면이 아무리 넓어져도 점 크기가 변하지 않는다 (타일이 반복될 뿐).
"""
import random

N, STEP = 6, 40                      # 6x6, 간격 40 -> 240x240 타일
S = N * STEP
R = 5.0
GREEN, SKY = "#49A942", "#00AEEF"

rng = random.Random(20261130)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" '
       f'width="{S}" height="{S}" fill="none">']
for r in range(N):
    for c in range(N):
        cx, cy = c * STEP + STEP / 2, r * STEP + STEP / 2
        v = rng.random()
        if v < 0.07:                               # 히트 — 초록 채움
            out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{R}" '
                       f'fill="{GREEN}" fill-opacity="0.55"/>')
        elif v < 0.17:                             # 하늘색 채움
            out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{R}" '
                       f'fill="{GREEN}" fill-opacity="0.26"/>')
        else:                                      # 나머지 — 테두리만
            out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{R-0.4:.1f}" '
                       f'stroke="{GREEN}" stroke-opacity="0.20" stroke-width="1.2"/>')
out.append("</svg>")
open("assets/img/dot-tile.svg", "w").write("\n".join(out))
print(f"assets/img/dot-tile.svg  {S}x{S}")
