import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

file_path = "Electrical Data/Diode_IV_Temperature.csv"

try:
    df = pd.read_csv(file_path)

    print("CSV loaded successfully!")
    print(df.columns)

except FileNotFoundError:
    print("Could not find the CSV file.")
    exit()


# Plot the diode I-V characteristics
plt.figure(1, figsize=(10, 6))

for temperature, group in df.groupby("T (C)"):

    plt.plot(
        group["V (V)"],
        group["I (mA)"],
        marker='o',
        linewidth=2,
        label=f"T = {temperature} °C"
    )

plt.title(
    "Diode I-V Characteristics at Different Temperatures",
    fontsize=14,
    fontweight='bold',
    pad=15
)

plt.xlabel(
    "Diode Voltage, $V$ (V)",
    fontsize=12,
    labelpad=10
)

plt.ylabel(
    "Diode Current, $I$ (mA)",
    fontsize=12,
    labelpad=10
)

plt.legend(
    title="Ambient Temperature",
    title_fontsize="11",
    loc="upper left",
    fontsize="10"
)

plt.grid(True, linestyle="--", alpha=0.6)

plt.tight_layout()

# Save as PNG at 350 dpi
plt.savefig(
    "diode_iv_temperature.png",
    dpi=350,
    format="png"
)

# Display the figure
plt.show()