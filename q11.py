import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


file_path = r"C:/EDA Lab/Electrical Data/DIODE_IV_Temperature.csv"
df = pd.read_csv(file_path)

plt.figure(figsize=(8, 5))

for v_gs, group in df.groupby('T (C)'):
    plt.plot(
    group['V (V)'], # x data
    group['I (mA)'], # y data
    marker='o', # a dot at every measured point
    linewidth=2, # thicker line
    label=f'$T$ = {v_gs} C ' # legend entry; {{ }} escapes a brace
 )


plt.title('MOSFET Output Characteristics ($I$ vs $V$)',
fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='Temperature', title_fontsize='11',
loc='upper left', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout() 
plt.savefig('q11.png', dpi=300)
plt.show()

'''
plt.plot(
    small_vds_df["V_GS (V)"],
    small_vds_df["I_D (mA)"],
    marker="s",
    linestyle="--",
    linewidth=2,
    label=f"$V_{{DS}} = {target_vds}\\text{{ V}}$ Data",
)


plt.plot(
    line_x,
    line_y,
    color="orange",
    linewidth=2,
    label=f"Local Fit ($m={m:.2f}$ mA/V)",
)

plt.xlabel("Gate-to-Source Voltage, $V_{GS}$ (V)")
plt.ylabel("Drain Current, $I_D$ (mA)")
plt.title(f"Transfer Characteristic at $V_{{DS}} = {target_vds}\\text{{ V}}$")
plt.legend()
plt.grid(True)
plt.show()
'''