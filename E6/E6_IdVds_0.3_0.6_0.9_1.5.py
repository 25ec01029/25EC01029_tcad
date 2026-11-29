import pandas as pd
import matplotlib.pyplot as plt

# Read CSV
data = pd.read_csv("IdVd_E6.csv")

# VGS = 0.3 V
VDS_03 = data.iloc[:, 0]
ID_03 = data.iloc[:, 1]

# VGS = 0.6 V
VDS_06 = data.iloc[:, 2]
ID_06 = data.iloc[:, 3]

# VGS = 0.9 V
VDS_09 = data.iloc[:, 4]
ID_09 = data.iloc[:, 5]

# VGS = 1.5 V
VDS_15 = data.iloc[:, 6]
ID_15 = data.iloc[:, 7]


# Plot
plt.plot(VDS_03, ID_03, label="VGS = 0.3 V")
plt.plot(VDS_06, ID_06, label="VGS = 0.6 V")
plt.plot(VDS_09, ID_09, label="VGS = 0.9 V")
plt.plot(VDS_15, ID_15, label="VGS = 1.5 V")

plt.xlabel("VDS (V)")
plt.ylabel("ID (A/um)")
plt.title("ID-VDS Output Characteristics")
plt.legend()
plt.grid()

plt.show()