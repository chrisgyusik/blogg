"""이어붙여도 끊기지 않는 등고선 타일.

주기함수의 합으로 장(field)을 만들면 타일 경계에서 선이 정확히 이어진다.
전자밀도 등위선 / 에너지 지형을 떠올리게 하는 모양.
"""
import matplotlib
matplotlib.use("Agg")
import numpy as np
import matplotlib.pyplot as plt

S = 520                      # 타일 한 변 (px)
N = 380                      # 계산 격자
GREEN = "#49A942"

u = np.linspace(0, 1, N, endpoint=False)
X, Y = np.meshgrid(u, u)
tp = 2 * np.pi

# 모든 항의 주기가 1 → 상하좌우로 매끄럽게 반복됨
F = (1.00 * np.sin(tp * X) * np.cos(tp * Y)
     + 0.62 * np.sin(2 * tp * X + 1.10) * np.sin(tp * Y + 0.40)
     + 0.45 * np.cos(tp * X + 2.00) * np.cos(2 * tp * Y + 0.90)
     + 0.26 * np.sin(3 * tp * X + 0.30) * np.cos(3 * tp * Y + 1.70))

levels = np.linspace(F.min() * 0.92, F.max() * 0.92, 17)
cs = plt.contour(X * S, Y * S, F, levels=levels)

paths = []
for i, segs in enumerate(cs.allsegs):
    emph = (i % 4 == 0)                      # 네 줄마다 하나는 진하게
    w, op = (1.5, 0.30) if emph else (1.0, 0.17)
    for seg in segs:
        if len(seg) < 6:
            continue
        # 부드러운 곡선이라 점을 솎아내도 모양이 유지된다
        pts = np.vstack([seg[::3], seg[-1]])
        d = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts)
        paths.append(f'<path d="{d}" stroke="{GREEN}" stroke-opacity="{op}" '
                     f'stroke-width="{w}" fill="none" stroke-linecap="round"/>')
plt.close()

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" '
       f'width="{S}" height="{S}" fill="none">\n' + "\n".join(paths) + "\n</svg>")
open("assets/img/contour-tile.svg", "w").write(svg)
print(f"assets/img/contour-tile.svg  {S}x{S}  선 {len(paths)}개  {len(svg)/1024:.0f} KB")
