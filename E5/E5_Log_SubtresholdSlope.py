import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# VDS = 0.05 V
# ============================================================

data_005 = pd.read_csv("IdVg_0.05_E5.csv")

VGS_005 = data_005.iloc[:, 0].values
ID_005 = data_005.iloc[:, 1].values

# Take log10 of drain current
logID_005 = np.log10(np.abs(ID_005))

# Select subthreshold region
# Change these limits if your graph shows a better straight-line region
mask_005 = (VGS_005 >= 0.2) & (VGS_005 <= 0.5)

# Linear fit: log10(ID) = m*VGS + c
m_005, c_005 = np.polyfit(
    VGS_005[mask_005],
    logID_005[mask_005],
    1
)

# Subthreshold slope
SS_005 = 1 / m_005

# Convert V/decade to mV/decade
SS_005_mV = SS_005 * 1000

print("Subthreshold slope at VDS = 0.05 V =",
      SS_005_mV, "mV/decade")


# ============================================================
# VDS = 0.4 V
# ============================================================

data_04 = pd.read_csv("IdVg_0.4_E5.csv")

VGS_04 = data_04.iloc[:, 0].values
ID_04 = data_04.iloc[:, 1].values

# Log of drain current
logID_04 = np.log10(np.abs(ID_04))

# Select subthreshold region
mask_04 = (VGS_04 >= 0.2) & (VGS_04 <= 0.5)

# Linear fit
m_04, c_04 = np.polyfit(
    VGS_04[mask_04],
    logID_04[mask_04],
    1
)

# Subthreshold slope
SS_04 = 1 / m_04

# Convert to mV/decade
SS_04_mV = SS_04 * 1000

print("Subthreshold slope at VDS = 0.4 V =",
      SS_04_mV, "mV/decade")


# ============================================================
# PLOT LOG GRAPH + FITS
# ============================================================

plt.semilogy(VGS_005, ID_005, label="VDS = 0.05 V")
plt.semilogy(VGS_04, ID_04, label="VDS = 0.4 V")

plt.xlabel("VGS (V)")
plt.ylabel("ID (A/um)")
plt.title("ID-VGS Characteristics (Log Scale)")
plt.legend()
plt.grid()

plt.show()