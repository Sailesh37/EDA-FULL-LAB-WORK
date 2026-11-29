import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ============================================================
# MOSFET ID-VDS Characteristics
# SPICE Level 1
# ============================================================

# Given parameters
tox = 10e-7          # oxide thickness in cm (10 nm)
NA = 1e16            # acceptor concentration, cm^-3
QF = 1e12            # fixed charge density, cm^-2
W = 4e-4             # width in cm (4 um)
L = 0.18e-4          # length in cm (0.18 um)
phi_m = 4.1          # Aluminium metal work function, eV
mu_n = 400            # electron mobility, cm^2/Vs

# Physical constants
q = 1.602e-19        # electron charge, C
eps0 = 8.854e-14     # vacuum permittivity, F/cm
eps_si = 11.7 * eps0
eps_ox = 3.9 * eps0

kT_q = 0.02585       # thermal voltage at 300 K
ni = 1e10             # intrinsic carrier concentration, cm^-3
v_t=0.006
lambda_=0.1

# ============================================================
# Calculate MOSFET parameters
# ============================================================

# Oxide capacitance per unit area
Cox = eps_ox / tox

# Fermi potential
phi_F = kT_q * np.log(NA / ni)+6*v_t

# Silicon work function
chi_si = 4.05
Eg = 1.12

phi_s = chi_si + (Eg / 2) + phi_F

# Metal-semiconductor work function difference
phi_ms = phi_m - phi_s

# Fixed oxide charge
Qf_charge = q * QF

# Flat-band voltage
Vfb = phi_ms - (Qf_charge / Cox)

# Body-effect coefficient
gamma = np.sqrt(2 * q * eps_si * NA) / Cox

# Threshold voltage
Vth = Vfb + 2 * phi_F + gamma * np.sqrt(2 * phi_F)

# MOSFET beta
beta = mu_n * Cox * (W / L)


# ============================================================
# Display calculated parameters
# ============================================================

print("MOSFET Parameters - SPICE Level 1")
print("------------------------------------")
print(f"Cox       = {Cox:.3e} F/cm^2")
print(f"phi_F     = {phi_F:.4f} V")
print(f"phi_ms    = {phi_ms:.4f} V")
print(f"Vfb       = {Vfb:.4f} V")
print(f"Vth       = {Vth:.4f} V")
print(f"beta      = {beta*1000:.4f} mA/V^2")


# ============================================================
# VDS range
# ============================================================

VDS = np.linspace(0, 4, 500)

# VGS values
VGS_values = [1, 2, 3]

colors = {
    1: 'blue',
    2: 'green',
    3: 'red'
}

# ============================================================
# OVERLAP: SPICE LEVEL 1 AND LEVEL 3
# ============================================================

plt.figure(1, figsize=(10, 6))


for VGS in VGS_values:

    # Overdrive voltage
    Vov = VGS - Vth

    # ========================================================
    # SPICE LEVEL 1
    # ========================================================

    ID_level1 = np.zeros_like(VDS)

    # Linear / Triode region
    linear_region = VDS < Vov

    ID_level1[linear_region] = (
        beta
        * (
            Vov * VDS[linear_region]
            - 0.5 * VDS[linear_region]**2
        )
    )

    # Saturation region
    saturation_region = VDS >= Vov

    ID_level1[saturation_region] = (
        0.5
        * beta
        * Vov**2
    )


    # ========================================================
    # SPICE LEVEL 3
    # ========================================================

    ID_level3 = np.zeros_like(VDS)

    # Linear / Triode region
    ID_level3[linear_region] = (
        beta
        * (
            Vov * VDS[linear_region]
            - 0.5 * VDS[linear_region]**2
        )
        * (
            1 + lambda_ * VDS[linear_region]
        )
    )

    # Saturation region
    ID_level3[saturation_region] = (
        0.5
        * beta
        * Vov**2
        * (
            1 + lambda_ * VDS[saturation_region]
        )
    )


    # ========================================================
    # Plot Level 1
    # ========================================================

    plt.plot(
        VDS,
        ID_level1 * 1000,
        linewidth=2,
        linestyle="-",
        color=colors[VGS],
        label=f"Spice Level 1, $V_{{GS}}$ = {VGS} V"
    )


    # ========================================================
    # Plot Level 3
    # ========================================================

    plt.plot(
        VDS,
        ID_level3 * 1000,
        linewidth=2,
        linestyle="--",
        color=colors[VGS],
        label=f"Spice Level 3, $V_{{GS}}$ = {VGS} V"
    )


# ============================================================
# Graph formatting
# ============================================================

plt.title(
    "MOSFET $I_D-V_{DS}$ Characteristics: "
    "SPICE Level 1 vs Level 3",
    fontsize=14,
    fontweight="bold",
    color=colors[VGS],
    pad=15
)

plt.xlabel(
    "Drain-to-Source Voltage, $V_{DS}$ (V)",
    fontsize=12,
    labelpad=10
)

plt.ylabel(
    "Drain Current, $I_D$ (mA)",
    fontsize=12,
    labelpad=10
)

plt.legend(
    title="MOSFET Model",
    title_fontsize="11",
    loc="upper left",
    fontsize="9"
)

plt.grid(True, linestyle="--", alpha=0.6)

plt.tight_layout()

# Save at 350 dpi
plt.savefig(
    "MOSFET_Level1_Level3_Overlap.png",
    dpi=350,
    format="png"
)

plt.show()