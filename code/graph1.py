import matplotlib.pyplot as plt
from matplotlib import font_manager, rc
import pandas as pd
import math

#한글 폰트 설정
font_path = "C:/Windows/Fonts/malgun.ttf"
font_name = font_manager.FontProperties(fname=font_path).get_name()
rc('font', family=font_name)

#실험 이름 설정
expName = "EXP1_3"
expTheme = "이상기체3"

#상수 설정
R_theory = 8.314

#처음 상태
V_first = 5.903E-4 / 3.928 #부피
rho = 1.225 #밀도
molecularMass = 28*0.79 + 32*0.21 #공기의 평균 분자량 계산(질소79%, 산소 21%)

#몰 수 계산
n = V_first * rho * 1000 / molecularMass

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

#time 값 불러오기
time = sub[f"Time (s) {expTheme}"].to_numpy()

#온도, 부피 보정
T -= 44
V /= 3.928

#R 계산
R = P * V / (n*T)

#평균, 표준편차 출력
print("평균: %f, 표준편차: %f"%(R.mean(), R.std()))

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

#time-nR Graph 그리기
plt.figure()
plt.axhline(R_theory, linestyle='--', color='red', label="R_Theory(8.314)")
plt.scatter(time, R, s=5, zorder = 3)
plt.ylim(bottom=0, top=9)
plt.xlim(left=0)
plt.ylabel("R(J/molㆍK)")
plt.xlabel("t(s)")
plt.legend()
plt.title(f"R-time Graph ({expName})")

plt.grid(True)
plt.savefig(f"R-time Graph ({expName})", dpi=300)
plt.show()
