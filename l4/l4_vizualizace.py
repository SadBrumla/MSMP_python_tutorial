import matplotlib.pyplot as plt


# Vstupní data (realistické hodnoty pro přeplňovaný motor 2.0 TSI)
n = [1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000, 5500, 6000] # Otáčky [ot/min]
Mt = [200, 320, 320, 320, 320, 320, 320, 310, 290, 260, 220]           # Točivý moment [Nm]
V_z = 2                                                            # Zdvihový objem [dm3]

Pe_list = []
pe_list = []


plt.plot(n,Mt)
plt.show()