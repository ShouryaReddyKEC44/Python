import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

file_path = r"C:/EDA Lab/Electrical Data/MOSFET_ID_VDS.csv"
df = pd.read_csv(file_path)

target_vgs = 3.0
if "V_GS (V)" in df.columns:
    vds_df = df[df["V_GS (V)"] == target_vgs].sort_values("V_DS (V)")
else:
    vds_df = df.sort_values("V_DS (V)")


vds_min_fit, vds_max_fit = 2.0, 4.0
local_df = vds_df[
    (vds_df["V_DS (V)"] >= vds_min_fit) & (vds_df["V_DS (V)"] <= vds_max_fit)
]

v_ds_fit = local_df["V_DS (V)"]
i_d_fit = local_df["I_D (mA)"]


m, c = np.polyfit(v_ds_fit, i_d_fit, 1)

x_intercept = (vds_df["I_D (mA)"].min() - c) / m


line_x = np.linspace(x_intercept, vds_df["V_DS (V)"].max() + 0.5, 100)
line_y = m * line_x + c


valid_mask = line_y >= vds_df["I_D (mA)"].min()
true_line_x = line_x[valid_mask]
true_line_y = line_y[valid_mask]

plt.figure(figsize=(8, 5))

plt.plot(
    vds_df["V_DS (V)"],
    vds_df["I_D (mA)"],
    marker="s",
    linestyle="--",
    linewidth=2,
    label=f"Data ($V_{{GS}} = {target_vgs}\\text{{ V}}$)",
)

plt.plot(
    true_line_x,
    true_line_y,
    color="orange",
    linewidth=2,
    label=f"Linear Extension ($m={m:.2f}$ mA/V)",
)

plt.xlabel("Drain-to-Source Voltage, $V_{DS}$ (V)")
plt.ylabel("Drain Current, $I_D$ (mA)")
plt.title("Output Characteristic ($I_D$ vs $V_{DS}$)")
plt.legend()
plt.grid(True)
plt.show()