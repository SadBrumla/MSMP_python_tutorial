import matplotlib.pyplot as plt 
import numpy as np

# relevantní data OCTAVIA
komp_pom = 16.
poc_valcu = 4
V_zdvihovy_cm3 = 1968.0 
V_zdvihovy_l = V_zdvihovy_cm3/1000
V_zdvihovy_l_na_valec = V_zdvihovy_l/poc_valcu

otacky = 4000
otacky_for_loop = [3000,4000,5000]

alpha = 1.5    # Stupeň zvýšení tlaku (izochorický přívod) - předpoklad
beta = 1.5     # Stupeň plnění (izobarický přívod) - předpoklad

# termodynamické konstanty
kappa = 1.4
r = 287

# --- 1. VÝPOČET ZÁKLADNÍCH OBJEMŮ ---
V_z = V_zdvihovy_l_na_valec / 1000  # Zdvihový objem jednoho válce [m³]
V_k = V_z / (komp_pom - 1)          # Kompresní objem (mrtvý prostor) [m³]
V1 = V_k + V_z                      # Celkový (maximální) objem válce [m³]

# --- 2. VÝPOČET STAVŮ V BODECH OBĚHU (Seiligerův/Duální oběh) ---
# Bod 1: Začátek komprese (sání)
p1 = 100000.  # Počáteční atmosférický tlak [Pa]

# Bod 2: Konec izoentropické komprese
V2 = V_k
p2 = p1 * (komp_pom ** kappa)

# Bod 3: Konec izochorického přívodu tepla (nárůst tlaku za stálého objemu)
V3 = V2
p3 = p2 * alpha

# Bod 4: Konec izobarického přívodu tepla (hoření za stálého tlaku, nárůst objemu)
p4 = p3
V4 = V3 * beta

# Bod 5: Konec izoentropické expanze (výfuk)
V5 = V1
p5 = p4 * ((V4 / V5) ** kappa)

# --- 3. PŘÍPRAVA DAT PRO GRAF (Aby křivky nebyly rovné čáry) ---
# Izoentropická komprese (1 -> 2)
V_komprese = np.linspace(V1, V2, 50)
p_komprese = p1 * ((V1 / V_komprese) ** kappa)

# Izoentropická expanze (4 -> 5)
V_expanze = np.linspace(V4, V5, 50)
p_expanze = p4 * ((V4 / V_expanze) ** kappa)

# --- 4. VYKRESLENÍ p-V DIAGRAMU ---
plt.figure(figsize=(9, 6))

# Vykreslení čar dějů
plt.plot(V_komprese, p_komprese, 'b-', linewidth=2, label='1-2: Izoentropická komprese')
plt.plot([V2, V3], [p2, p3], 'r-', linewidth=2, label='2-3: Izochorický přívod tepla')
plt.plot([V3, V4], [p3, p4], 'g-', linewidth=2, label='3-4: Izobarický přívod tepla')
plt.plot(V_expanze, p_expanze, 'm-', linewidth=2, label='4-5: Izoentropická expanze')
plt.plot([V5, V1], [p5, p1], 'k--', linewidth=2, label='5-1: Izochorický odvod tepla (výfuk)')

# Zvýraznění a popis uzlových bodů
V_body = [V1, V2, V3, V4, V5]
p_body = [p1, p2, p3, p4, p5]
plt.scatter(V_body, p_body)

for i, (v, p) in enumerate(zip(V_body, p_body)):
    plt.annotate(f' Bod {i+1}', (v, p), textcoords="offset points", xytext=(5,5), fontsize=11)

# Estetika grafu
plt.title('Ideální Seiligerův oběh (p-V diagram) - 2.0 TDI', fontsize=14, pad=15)
plt.xlabel('Objem $V$ [m³]', fontsize=12)
plt.ylabel('Tlak $p$ [Pa]', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout()

plt.show()

# --- 5. VÝPOČET PRÁCE A VÝKONU ---
# Předpoklady pro výpočet výkonu
otacky = 4000  # Zvolené otáčky motoru [1/min]
tau = 2        # Dvoudobý = 1, Čtyřdobý = 2 (čtyřtaktní motor má 1 pracovní oběh za 2 otáčky)

# 1. Práce během izoentropické komprese (1 -> 2)
# Plyn stlačujeme, práce je záporná (dodáváme ji)
W_12 = (p1 * V1 - p2 * V2) / (kappa - 1)

# 2. Práce během izobarického hoření (3 -> 4)
# Plyn se rozpíná za stálého tlaku
W_34 = p3 * (V4 - V3)

# 3. Práce během izoentropické expanze (4 -> 5)
# Plyn expanduje a koná užitečnou práci
W_45 = (p4 * V4 - p5 * V5) / (kappa - 1)

# Izochorické děje (2->3 a 5->1) nemění objem, mechanická práce je v nich 0.
# Celková indikovaná práce jednoho cyklu (součet plochy v p-V diagramu) [Joul]
W_cykl = W_12 + W_34 + W_45

# Výpočet výkonu [W] (Práce * počet cyklů za sekundu)
vykon_valec_W = W_cykl * (otacky / (60 * tau))
vykon_valec_kW = vykon_valec_W / 1000

# Celkový výkon motoru
vykon_motor_kW = vykon_valec_kW * poc_valcu

# --- VÝPIS VÝSLEDKŮ ---
print("-" * 40)
print(f"Práce 1 cyklu (1 válec): {W_cykl:.1f} J")
print(f"Teoretický výkon 1 válce: {vykon_valec_kW:.2f} kW")
print(f"Teoretický výkon motoru:  {vykon_motor_kW:.2f} kW")
print("-" * 40)