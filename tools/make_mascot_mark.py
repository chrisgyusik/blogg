"""DeiNoN 마스코트를 평면 벡터 마크로.

로고가 평면 벡터이므로 같은 언어로 그린다. 3D 렌더는 작은 크기에서 뭉개진다.
"""
W = 64
BODY   = "#FFFFFF"
EDGE   = "#C3CEDB"
EAR    = "#A9C8E6"
EAR_E  = "#8FB3D8"
VISOR  = "#1B2430"
EYE    = "#FFFFFF"

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {W}" width="{W}" height="{W}" fill="none">
  <!-- 귀 -->
  <rect x="2.5" y="23" width="11" height="18" rx="5.5" fill="{EAR}" stroke="{EAR_E}" stroke-width="1.4"/>
  <rect x="50.5" y="23" width="11" height="18" rx="5.5" fill="{EAR}" stroke="{EAR_E}" stroke-width="1.4"/>
  <!-- 머리 -->
  <rect x="8" y="9" width="48" height="46" rx="19" fill="{BODY}" stroke="{EDGE}" stroke-width="1.8"/>
  <!-- 바이저 -->
  <rect x="15" y="20" width="34" height="23" rx="10" fill="{VISOR}"/>
  <!-- 눈 -->
  <ellipse cx="25.5" cy="31.5" rx="3.6" ry="5" fill="{EYE}"/>
  <ellipse cx="38.5" cy="31.5" rx="3.6" ry="5" fill="{EYE}"/>
</svg>'''
open("assets/img/deinon-mark.svg", "w").write(svg)
print("assets/img/deinon-mark.svg")
