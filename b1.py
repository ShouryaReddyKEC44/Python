import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

Cox = (3.45 * 1e-13)/1e-6

Phi_f = 0.026 * np.log(1e16/1.5e10)
Phi_s = 4.05 + 0.56 + Phi_f
Phi_ms = 4.16 - Phi_s

V_FB = Phi_ms - 1e12*1.6e-19/Cox

Vth = V_FB + 2 * Phi_f + np.sqrt(2 * 1.6*1e-19 * 1e16 * 11.7 * 8.854e-14 * 2 * Phi_f)/Cox

gamma = np.sqrt(2 * 1.6*1e-19 * 1e16 * 11.7 * 8.854e-14 * 2 * Phi_f)/Cox

alpha = 1 + gamma/(2*np.sqrt(2*Phi_f))

v_ds_vals = np.linspace(0, 0.8, 0.01)

data = {"V_GS":[], "V_DS":[], "I_D":[]}
i_d = []
for v_gs in range(1, 4):
    for v_ds in v_ds_vals:
        data["V_GS"].append(v_gs)
        data["V_DS"].append(v_ds)
        if(v_ds < (v_gs - Vth)/alpha ):
            data["I_D"].append(400 * Cox * (4/0.18) * ((v_gs - Vth)*v_ds - alpha * (v_ds*v_ds)/2)*1000 * (1 + 0.1e-1*v_ds))
        else:
            data["I_D"].append(200 * Cox * (4/(0.18* alpha)) * (v_gs - Vth)**2 * (1 + 0.1e-1*v_ds)* 1000 )


df = pd.DataFrame(data)

plt.figure(figsize=(8, 5))

for v_gs, group in df.groupby('V_GS'):
    plt.plot(
    group['V_DS'], # x data
    group['I_D'], # y data
    linewidth=2, # thicker line
    label=f'V_GS = {v_gs} V' # legend entry; {{ }} escapes a brace
 )


plt.title('MOSFET Output Characteristics ($I$ vs $V$)',
fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='Gate Volage', title_fontsize='11',
loc='upper left', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout() 
plt.savefig('q13.png', dpi=300)
plt.show()

print(alpha)