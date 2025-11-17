import matplotlib.pyplot as plt
from matplotlib import font_manager, rc
import pandas as pd
import math
import numpy as np

#한글 폰트 설정
font_path = "C:/Windows/Fonts/malgun.ttf"
font_name = font_manager.FontProperties(fname=font_path).get_name()
rc('font', family=font_name)

#실험 이름 설정
expName = "EXP3_1"
expTheme = "단열1"

#상수 설정
R = 8.314
rho = 1.225
molecularMass = 28*0.79 + 32*0.21 #공기의 평균 분자량 계산(질소79%, 산소 21%)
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

#몰 수 계산
n = V[0] * rho * 1000 / molecularMass #nRT 계산

#내부에너지 변화량 계산
deltaU = 5/2*n*R*(T[-1]-T[0])
print(f"내부에너지 변화량: {deltaU:.6f}")

#수치적분으로 넓이 구하기
area = -np.trapezoid(P, V)
print(f"수치적분: {area:.6f}", end=' ')

#한 일 계산
W = P[0]*V[0]/(gamma-1) * ((V[0]/V[-1])**(gamma-1) - 1)
print(f"이론값: {W:.6f}", end=' ')

#오차율 계산
print("오차율: %f%%"%(math.fabs(area-W)/W*100))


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
