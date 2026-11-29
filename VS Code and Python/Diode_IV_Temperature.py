import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
file_path = "Electrical Data/Diode_IV_Temperature.csv"
df = pd.read_csv(file_path)

# Get the different temperatures
temperatures = df["T (C)"].unique()

# Create the plot
plt.figure(figsize=(8, 6))

# Plot I-V characteristics for each temperature
for T in temperatures:
    data = df[df["T (C)"] == T]

    plt.plot(
        data["V (V)"],
        data["I (mA)"],
        marker="o",
        linewidth=1.5,
        label=f"{T} °C"
    )

# Add labels and title
plt.xlabel("Diode Voltage, V (V)")
plt.ylabel("Diode Current, I (mA)")
plt.title("Diode I-V Characteristics at Different Temperatures")

# Add legend and grid
plt.legend()
plt.grid(True)

# Make the layout neat
plt.tight_layout()

# Save as PNG at 350 dpi
plt.savefig("Diode_IV_Temperature.png", dpi=350, format="png")

# Display the graph
plt.show()