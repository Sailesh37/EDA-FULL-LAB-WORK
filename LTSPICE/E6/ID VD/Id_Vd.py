import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

file_path = 'E6/ID VD/Id_Vd.txt'

df = pd.read_csv(file_path, sep='\t')

print(df.head())
print(df.columns)
print(df.shape)
print(df.describe())

# Convert current columns to numerical values
df['I(Id_TCAD)'] = pd.to_numeric(df['I(Id_TCAD)'], errors='coerce')
df['Id(M1)'] = pd.to_numeric(df['Id(M1)'], errors='coerce')

# Gate voltage
Vd_lt = df['time']
Vd_tcad = df['time']

# Drain current in mA
Id_lt = df['Id(M1)']
Id_lt_mA = Id_lt * 1000

Id_tcad = df['I(Id_TCAD)']
Id_tcad_mA = Id_tcad * 1000

# Plot Id-Vg characteristics
plt.figure(1, figsize=(10, 6))

plt.plot(
    Vd_lt,
    Id_lt_mA,
    linewidth=2,
    label='LTSPICE Model'
)

plt.plot(
    Vd_tcad,
    Id_tcad_mA,
    linewidth=0.2,
    label='TCAD Model',
    marker='o',
    markersize='3'
)

plt.title('Id-Vd Characteristics')
plt.xlabel('Drain Voltage, $V_D$ (V)')
plt.ylabel('Drain Current, $I_D$ (mA)')

plt.legend(
    title='MODEL',
    loc='upper left',
    title_fontsize=11,
    fontsize=10
)

plt.grid(True, linestyle='--', alpha=0.6)

# Save before displaying
plt.savefig('E6/ID VD/Id_Vd.png', dpi=300)

print("Graph saved successfully.")

plt.show()