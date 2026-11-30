"""히어로 배경 패턴 생성 — 화합물 격자에서 소수만 '히트'로 걸리는 모습.

재현 가능하도록 고정 시드를 쓴다. 결과:
  assets/img/hero-pattern.svg        밝은 배경용
  assets/img/hero-pattern-dark.svg   어두운 배경용
"""

import random

SKY, GREEN = "#00aeef", "#49a942"
COLS, ROWS, STEP, R = 22, 17, 26, 5.2
W, H = COLS * STEP, ROWS * STEP

# 왼쪽은 본문과 겹치므로 서서히 사라지게 한다
def fade(col):
    t = col / (COLS - 1)
    return t**1.7


def build(base_alpha, hit_alpha):
    rng = random.Random(20261130)          # 고정 시드
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
           f'width="{W}" height="{H}" fill="none" role="presentation">']
    for r in range(ROWS):
        for c in range(COLS):
            cx, cy = c * STEP + STEP / 2, r * STEP + STEP / 2
            f = fade(c)
            if f < 0.02:
                continue
            roll = rng.random()
            if roll < 0.055:               # 히트 — 초록, 꽉 참
                col, a, rad = GREEN, hit_alpha * f, R
            elif roll < 0.20:              # 유망 — 하늘색, 꽉 참
                col, a, rad = SKY, hit_alpha * f * 0.85, R
            else:                          # 나머지 라이브러리 — 테두리만
                col, a, rad = SKY, base_alpha * f, R * 0.92
            if a < 0.012:
                continue
            if roll < 0.20:
                out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rad:.1f}" '
                           f'fill="{col}" fill-opacity="{a:.3f}"/>')
            else:
                out.append(f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{rad:.1f}" '
                           f'stroke="{col}" stroke-opacity="{a:.3f}" stroke-width="1.5"/>')
    out.append("</svg>")
    return "\n".join(out)


for path, base, hit in [("assets/img/hero-pattern.svg", 0.30, 0.85),
                        ("assets/img/hero-pattern-dark.svg", 0.38, 0.95)]:
    with open(path, "w") as fh:
        fh.write(build(base, hit))
    print(f"{path}  ({W}x{H})")
