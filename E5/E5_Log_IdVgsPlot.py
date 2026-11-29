import pandas as pd
import matplotlib.pyplot as plt

# VDS = 0.05 V
data_005 = pd.read_csv("IdVg_0.05_E5.csv")
VGS_005 = data_005.iloc[:, 0]
ID_005 = data_005.iloc[:, 1]

# VDS = 0.4 V
data_04 = pd.read_csv("IdVg_0.4_E5.csv")
VGS_04 = data_04.iloc[:, 0]
ID_04 = data_04.iloc[:, 1]

# Plot both on logarithmic scale
plt.semilogy(VGS_005, ID_005, label="VDS = 0.05 V")
plt.semilogy(VGS_04, ID_04, label="VDS = 0.4 V")

plt.xlabel("VGS (V)")
plt.ylabel("ID (A/um)")
plt.title("ID-VGS Characteristics (Log Scale)")
plt.legend()
plt.grid()
plt.show()