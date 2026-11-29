import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

file_path = 'E2/S2.txt'

df = pd.read_csv(file_path, sep='\t')

print(df.head())
print(df.columns)
print(df.shape)
print(df.describe())

Vg_005 = df['Vg']
Id_005 = df['Id(M1)']
Id_005_mA = Id_005 * 1000

Vg_11 = df['Vg']
Id_11 = df['Id(M2)']
Id_11_mA = Id_11 * 1000

# Threshold voltage extraction

mask = (Vg_005 >= 0.4) & (Vg_005 <= 0.6)
Vg_005_fit = Vg_005[mask]
Id_005_fit = Id_005[mask]

m, c = np.polyfit(Vg_005_fit, Id_005_fit, 1)
Vth_005 = -c / m

mask = (Vg_11 >= 0.4) & (Vg_11 <= 1.0)
Vg_11_fit = Vg_11[mask]
Id_11_fit = Id_11[mask]

m, c = np.polyfit(Vg_11_fit, Id_11_fit, 1)
Vth_11 = -c / m

print(f"Threshold Voltage (Vd = 0.05 V) = {Vth_005:.4f} V")
print(f"Threshold Voltage (Vd = 1.1 V) = {Vth_11:.4f} V")

# ION and IOFF extraction

Ion_005 = df.loc[df['Vg'] == 1.1, 'Id(M1)'].iloc[0]
Ioff_005 = df.loc[df['Vg'] == 0.0, 'Id(M1)'].iloc[0]

Ion_11 = df.loc[df['Vg'] == 1.1, 'Id(M2)'].iloc[0]
Ioff_11 = df.loc[df['Vg'] == 0.0, 'Id(M2)'].iloc[0]

# Print results in microamperes

print("\n--- I_ON and I_OFF ---")

print("Vd = 0.05 V")
print(f"I_ON  = {Ion_005 * 1e6:.6f} µA")
print(f"I_OFF = {Ioff_005 * 1e6:.6f} µA")

print("\nVd = 1.1 V")
print(f"I_ON  = {Ion_11 * 1e6:.6f} µA")
print(f"I_OFF = {Ioff_11 * 1e6:.6f} µA")

# Plot Id-Vg characteristics

plt.figure(1, figsize=(10, 6))

plt.plot(
    Vg_005,
    Id_005_mA,
    linewidth=2,
    label='$V_D$ = 0.05 V'
)

plt.plot(
    Vg_11,
    Id_11_mA,
    linewidth=2,
    label='$V_D$ = 1.1 V'
)

plt.title('Id-Vg Characteristics')
plt.xlabel('Gate Voltage, $V_G$ (V)')
plt.ylabel('Drain Current, $I_D$ (mA)')
plt.legend(
    title='Drain Voltage',
    loc='upper left',
    title_fontsize=11,
    fontsize=10
)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('E2/Id_Vg.png', dpi=300)
plt.show()

plt.figure(2, figsize=(10, 6))

# Exclude zero or negative currents because logarithmic axes cannot display them

Id_005_log = Id_005.where(Id_005 > 0)

Id_11_log = Id_11.where(Id_11 > 0)

plt.semilogy(
    Vg_005,
    Id_005_log,
    linewidth=2,
    label='$V_D$ = 0.05 V'
)

plt.semilogy(
    Vg_11,
    Id_11_log,
    linewidth=2,
    label='$V_D$ = 1.1 V'
)

plt.title('Id-Vg Characteristics (Logarithmic Scale)')
plt.xlabel('Gate Voltage, $V_G$ (V)')
plt.ylabel('Drain Current, $I_D$ (A)')
plt.legend(
    title='Drain Voltage',
    loc='upper left',
    title_fontsize=11,
    fontsize=10
)

plt.grid(True, which='both', linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('E2/Id_Vg_log.png', dpi=300)
plt.show()