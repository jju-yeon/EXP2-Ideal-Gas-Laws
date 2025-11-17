import matplotlib.pyplot as plt
from matplotlib import font_manager, rc
import pandas as pd
import math
import numpy as np

#부피 값이 반복될경우 한 과정이 종료된 것으로 판명
def repeatSearch(arr, startIdx, repeat=15):
    count = 1
    current = arr[startIdx]
    for i in range(startIdx+1, len(arr)):
        if math.fabs(arr[i] - current) <= 1E-6:
            count += 1
            if count >= repeat:
                return i - repeat + 1
        else:
            count = 1
            current = arr[i]
    return len(arr)


#한글 폰트 설정
font_path = "C:/Windows/Fonts/malgun.ttf"
font_name = font_manager.FontProperties(fname=font_path).get_name()
rc('font', family=font_name)

#실험 이름 설정
expName = "EXP4_1"
expTheme = "오토사이클1"

#상수 설정
gamma = 1.4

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

#위쪽 압력 곡선 넓이 구하기
idx1 = 1
while math.fabs(V[0] - V[idx1]) <= 1E-6:
    idx1 += 1
idx2 = repeatSearch(V, idx1)

P1 = P[idx1:idx2]
V1 = V[idx1:idx2]
area1 = -np.trapezoid(P1, V1)

#아래쪽 압력 곡선 넓이 구하기
idx3 = idx2+1
while math.fabs(V[idx3] - V[idx2]) <= 1E-6:
    idx3 += 1
idx4 = repeatSearch(V, idx3)
P2 = P[idx3:idx4]
V2 = V[idx3:idx4]
area2 = np.trapezoid(P2, V2)
print(f"위쪽 압력 곡선: {area1:.6f}, 아래쪽 압력 곡선: {area2:.6f}")

#열효율 계산
eff = (area1-area2)/area1
eff_theory = 1-1/((V.max()/V.min())**(gamma-1))
print("열효율: %.6f, 이론값: %.6f, 오차율: %.6f%%"%(eff, eff_theory, math.fabs((eff-eff_theory)/eff_theory*100)))


#PVT Graph 그리기
plt.figure()
plt.scatter(V, P, c=T, cmap='jet', s=5, vmin=230, vmax=350)
plt.ylabel("Pressur(Pa)")
plt.xlabel("Volume(m³)")
plt.title(f"PVT Graph ({expName})")

cbar = plt.colorbar()
cbar.set_label("Temperature (K)")
plt.grid(True)
plt.savefig(f"PVT Graph ({expName})", dpi=300)

plt.show()
