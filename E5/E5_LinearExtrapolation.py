import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# VDS = 0.05 V
# ============================================================

data_005 = pd.read_csv("IdVg_0.05_E5.csv")

VGS_005 = data_005.iloc[:, 0].values
ID_005 = data_005.iloc[:, 1].values

# Calculate transconductance gm = dID/dVGS
gm_005 = np.gradient(ID_005, VGS_005)

# Find maximum gm
peak_005 = np.argmax(gm_005)

# Take points around maximum gm for linear fitting
points = 7
start_005 = peak_005 - points // 2
end_005 = peak_005 + points // 2 + 1

# Linear fit: ID = m*VGS + c
m_005, c_005 = np.polyfit(
    VGS_005[start_005:end_005],
    ID_005[start_005:end_005],
    1
)

# VTH occurs when ID = 0
VTH_005 = -c_005 / m_005

print("VTH at VDS = 0.05 V =", VTH_005, "V")


# ============================================================
# VDS = 0.4 V
# ============================================================

data_04 = pd.read_csv("IdVg_0.4_E5.csv")

VGS_04 = data_04.iloc[:, 0].values
ID_04 = data_04.iloc[:, 1].values

# Calculate transconductance
gm_04 = np.gradient(ID_04, VGS_04)

# Find maximum gm
peak_04 = np.argmax(gm_04)

# Take points around maximum gm
start_04 = peak_04 - points // 2
end_04 = peak_04 + points // 2 + 1

# Linear fit
m_04, c_04 = np.polyfit(
    VGS_04[start_04:end_04],
    ID_04[start_04:end_04],
    1
)

# VTH
VTH_04 = -c_04 / m_04

print("VTH at VDS = 0.4 V =", VTH_04, "V")


# ============================================================
# PLOT BOTH WITH LINEAR EXTRAPOLATION
# ============================================================

plt.plot(VGS_005, ID_005, label="VDS = 0.05 V")
plt.plot(VGS_04, ID_04, label="VDS = 0.4 V")

# Extrapolation lines
xfit_005 = np.linspace(0, VGS_005[end_005 - 1], 100)
yfit_005 = m_005 * xfit_005 + c_005

xfit_04 = np.linspace(0, VGS_04[end_04 - 1], 100)
yfit_04 = m_04 * xfit_04 + c_04

plt.plot(xfit_005, yfit_005, "--",
         label="Linear fit, VDS = 0.05 V")

plt.plot(xfit_04, yfit_04, "--",
         label="Linear fit, VDS = 0.4 V")

# Mark VTH
plt.axvline(VTH_005, linestyle=":")
plt.axvline(VTH_04, linestyle=":")

plt.xlabel("VGS (V)")
plt.ylabel("ID (A/um)")
plt.title("VTH by Linear Extrapolation")
plt.legend()
plt.grid()
plt.show()