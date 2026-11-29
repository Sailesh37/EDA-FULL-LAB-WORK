import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file_path = 'E3/S3.txt'
try:
    df = pd.read_csv(file_path, sep='\t')
    print("CSV file successfully loaded!")
    print(df.columns) # ALWAYS check the exact column names
except FileNotFoundError:
    print(f"Error: Could not find ’{file_path}’. Check the path and try again.")
    exit()

Vd_03 = df['Vd']
Id_03 = df['Id(M1)']
Id_03_mA = Id_03 * 1e3

Vd_06 = df['Vd']
Id_06 = df['Id(M2)']
Id_06_mA = Id_06 * 1e3

Vd_09 = df['Vd']
Id_09 = df['Id(M3)']
Id_09_mA = Id_09 * 1e3

Vd_15 = df['Vd']
Id_15 = df['Id(M4)']
Id_15_mA = Id_15 * 1e3

plt.figure(1, figsize= (10 ,6))

plt.plot(
    Vd_03,
    Id_03_mA,
    linewidth=2,
    label= '$V_G$ = 0.3V'
)
plt.plot(
    Vd_06,
    Id_06_mA,
    linewidth=2,
    label= '$V_G$ = 0.6V'
)
plt.plot(
    Vd_09,
    Id_09_mA,
    linewidth=2,
    label= '$V_G$ = 0.9V'
)
plt.plot(
    Vd_15,
    Id_15_mA,
    linewidth=2,
    label= '$V_G$ = 1.5V'
)
plt.title('IdVd characteristics')
plt.xlabel('Drain Voltage,$V_D$V')
plt.ylabel('Drain Current,$I_D(mA$')
plt.legend(title = 'Gate Voltage',title_fontsize='11', loc='upper left', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('IdVd.png', dpi=300)
plt.show()

# Output resistance at VGS = 1.5 V

# Output resistance at VGS = 1.5 V

mask = (Vd_15 >= 1) & (Vd_15 <= 1.5)

Vd_15_sat = Vd_15[mask].to_numpy()
Id_15_sat = Id_15[mask].to_numpy()

# Calculate output conductance
gds = np.gradient(Id_15, Vd_15)

gds_sat = np.gradient(Id_15_sat, Vd_15_sat)

gds_avg = np.mean(gds_sat)

# Calculate output resistance

ro = 1 / gds_avg

print(f"Average gds = {gds_avg:.6e} S")

print(f"Output resistance = {ro / 1e3:.6f} kOhm")

# Convert to width-normalized output resistance

W_um = 1.0  # Replace with your actual transistor width in micrometres

ro_normalized = (ro / 1e3) * W_um

print(f"Normalized output resistance = {ro_normalized:.6f} kOhm.um")

# Plot output conductance at VGS = 1.5 V

plt.figure(2, figsize=(10, 6))

plt.plot(
    Vd_15,
    gds * 1e6,
    linewidth=2,
    label=r'$V_{GS} = 1.5\,V$'
)

plt.title(r'Output Conductance at $V_{GS} = 1.5\,V$')
plt.xlabel(r'Drain Voltage, $V_D$ (V)')
plt.ylabel(r'Output Conductance, $g_{ds}$ ($\mu$S)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig('Output Conductance.png', dpi=300)
plt.show()