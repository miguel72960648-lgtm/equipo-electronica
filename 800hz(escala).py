import numpy as np
import matplotlib.pyplot as plt

f = 800.0               
R = 200.0               
C = 8.5e-6              
V_in_peak = 5.0        


w = 2 * np.pi * f
wRC = w * R * C

fase_rad = -np.arctan(wRC) 
amplitud_Vc_real = V_in_peak / np.sqrt(1 + (wRC)**2)


factor_escala_pantalla = V_in_peak / amplitud_Vc_real

t = np.linspace(0, 0.0025, 1000) 

V_in = V_in_peak * np.sin(w * t)                        
V_c_pantalla = amplitud_Vc_real * factor_escala_pantalla * np.sin(w * t + fase_rad)            

plt.style.use('dark_background')
fig, ax = plt.subplots(figsize=(10, 6), facecolor='#121212')
ax.set_facecolor('#1a0505')

ax.plot(t * 1000, V_in, color='#FFFF00', linewidth=2.5, label='CH1: V Entrada (Amarilla)')
ax.plot(t * 1000, V_c_pantalla, color='#00BFFF', linewidth=2.5, label='CH2: V Capacitor (Escala Ajustada)')

ax.set_title(f"Osciloscopio Simulado - Freq: {f} Hz | Escala: 250 µs/div", color='white', pad=15)
ax.set_xlabel('Tiempo (milisegundos)', color='white')
ax.set_ylabel('Voltaje (Visual)', color='white')

ax.set_xticks(np.arange(0, 2.75, 0.25))
ax.set_yticks(np.arange(-6, 7, 2))

ax.grid(color='#555555', linestyle='--', linewidth=1, alpha=0.8)

ax.axhline(0, color='#888888', linewidth=1.5)
ax.axvline(1.25, color='#888888', linewidth=1.5) 

ax.legend(loc='upper right', facecolor='#222222', edgecolor='white')

plt.tight_layout()
plt.show()

print(f"Desfase visualizado: {np.degrees(fase_rad):.2f}°")
print("Nota: La amplitud del Canal 2 ha sido ajustada visualmente para coincidir con la captura del osciloscopio.")