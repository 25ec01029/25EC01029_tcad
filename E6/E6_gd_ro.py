import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read CSV
data = pd.read_csv("IdVd_E6.csv")

# VGS = 1.5 V (highest VGS)
VDS = data.iloc[:, 6].values
ID = data.iloc[:, 7].values

# Calculate gd using np.gradient
gd = np.gradient(ID, VDS)

# Select saturation region
sat = VDS >= 0.5

# Average gd in saturation
gd_sat = np.mean(gd[sat])

# Calculate ro
ro = 1 / gd_sat

# Convert to kOhm.um
ro_kohm_um = ro / 1000

# Print only final result
print("VGS = 1.5 V")
print("Saturation region: VDS >= 0.5 V")
print("gd =", gd_sat, "A/(um.V)")
print("ro =", ro_kohm_um, "kOhm.um")

# Plot gd
plt.plot(VDS, gd)
plt.xlabel("VDS (V)")
plt.ylabel("gd (A/(um.V))")
plt.title("Output Conductance at VGS = 1.5 V")
plt.grid()
plt.show()