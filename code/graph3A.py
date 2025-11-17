import matplotlib.pyplot as plt
from matplotlib import font_manager, rc
import pandas as pd
import math
import numpy as np

#한글 폰트 설정
font_path = "C:/Windows/Fonts/malgun.ttf"
font_name = font_manager.FontProperties(fname=font_path).get_name()
rc('font', family=font_name)
plt.rcParams['axes.unicode_minus'] = False

#실험 이름 설정
expName = "EXP3_3"
expTheme = "단열3"


#엑셀 불러오기
df = pd.read_excel("Capstone Data.xlsx", engine="openpyxl")

#불러올 행 결정하기
cols = [f"Volume (m³) {expTheme}",
        f"Pressure (Pa) {expTheme}",
        f"Temperature (K) {expTheme}",
        f"Time (s) {expTheme}"]

#빈 셀 제거
sub = df[cols].dropna()

#x, y, color 값 불러오기
P = sub[f"Pressure (Pa) {expTheme}"].to_numpy()
V = sub[f"Volume (m³) {expTheme}"].to_numpy()
T = sub[f"Temperature (K) {expTheme}"].to_numpy()

#온도, 부피 보정
T -= 44
V /= 3.928


#lnV, lnP 계산
lnV = np.log(V)
lnP = np.log(P)

#lnP-lnV Graph 그리기
plt.figure()
plt.scatter(lnV, lnP, c=T, cmap='jet', s=5, zorder = 3, vmin=230, vmax=350)
plt.ylabel("Pressur(ln(Pa))")
plt.xlabel("Volume(ln(m³))")
plt.title(f"ln(P)-ln(V) Graph ({expName})")

cbar = plt.colorbar()
cbar.set_label("Temperature (K)")
plt.grid(True)

#직선 피팅
a, b = np.polyfit(lnV, lnP, 1)
print("기울기 = %.6f, 오차율 = %.6f%%"%(a, math.fabs(a-(-1.4))/1.4*100))

#그래프에 표시
x_fit = np.linspace(lnV.min(), lnV.max(), 200)
y_fit = a * x_fit + b

plt.plot(x_fit, y_fit, linestyle='--', color='blue', zorder = 4, linewidth=1,
         label=f"선형 회귀: y={a:.3f}x+{b:.3f}")
plt.legend()

#그래프 출력
plt.savefig(f"ln(P)-ln(V) Graph ({expName})", dpi=300)
plt.show()
