import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

v_t=0.02585 
I_s=1e-12

VD=np.linspace(0, 0.8, 80)

N=[1,1.5,2]

plt.figure(1, figsize=(10,6))

for n in N:
    I_d=np.zeros_like(VD)

    I_d=I_s*(np.exp(VD/(n*v_t))-1)
    plt.plot(
        VD,
        I_d,
        linewidth=2,
        linestyle='-',
        label=f"Ideality factor, n={n}"
    )

plt.title(
    "Diode $I_D-V_D$ Characteristics",
    fontsize=14,
    fontweight='bold',
    pad=15 
)

plt.xlabel(
    "Diode Voltages $V_D$ (V)",
    fontsize=12,
    labelpad=10
)

plt.ylabel(
    "Diode Current $I_D$ (A)",
    fontsize=12,
    labelpad=10
)

plt.legend(
    title="Ideality factor",
    title_fontsize=11,
    loc="upper left",
    fontsize=9
)

plt.grid(True, linestyle='--',alpha=0.6)

plt.savefig(
    "Diode Characterictis.png",
    dpi=350,
    format="png"
)
plt.show()

plt.figure(2, figsize=(10,6))

for n in N:
    I_d=np.zeros_like(VD)

    I_d=I_s*(np.exp(VD/(n*v_t))-1)
    plt.semilogy(
        VD,
        I_d,
        linewidth=2,
        linestyle='-',
        label=f"Ideality factor, n={n}"
    )

plt.title(
    "Diode $I_D-V_D$ Characteristics",
    fontsize=14,
    fontweight='bold',
    pad=15 
)

plt.xlabel(
    "Diode Voltages $V_D$ (V)",
    fontsize=12,
    labelpad=10
)

plt.ylabel(
    "Diode Current Log($I_D$)",
    fontsize=12,
    labelpad=10
)

plt.legend(
    title="Ideality factor",
    title_fontsize=11,
    loc="upper left",
    fontsize=9
)

plt.grid(True, linestyle='--',alpha=0.6)

plt.savefig(
    "Diode Characterictis(Log Scale View).png",
    dpi=350,
    format="png"
)
plt.show()

plt.figure(3, figsize=(10,6))

for n in N:
    I_d=np.zeros_like(VD)

    I_d=I_s*(np.exp(VD/(n*v_t))-1)

    did_dvd=np.gradient(I_d, VD)

    plt.semilogy(
        VD,
        did_dvd,
        linewidth=2,
        linestyle='-',
        label=f"Ideality factor, n={n}"
    )

plt.title(
    "Small signal Diode Conductance $g_D$",
    fontsize=14,
    fontweight='bold',
    pad=15 
)

plt.xlabel(
    "Diode Voltages $V_D$ (V)",
    fontsize=12,
    labelpad=10
)

plt.ylabel(
    "Diode conductance $g_D$",
    fontsize=12,
    labelpad=10
)

plt.legend(
    title="Ideality factor",
    title_fontsize=11,
    loc="upper left",
    fontsize=9
)

plt.grid(True, linestyle='--',alpha=0.6)

plt.savefig(
    "Diode Conductance.png",
    dpi=350,
    format="png"
)
plt.show()