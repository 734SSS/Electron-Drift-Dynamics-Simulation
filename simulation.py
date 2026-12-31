import numpy as np
import matplotlib.pyplot as plt

# Elektron yükü (C), kütlesi (kg) ve örnek giriş (V/m)
q, m = -1.602176634e-19, 9.10938e-31
nu, E0 = 1e9, 10.0
tau = 1 / nu
v_ss = q * E0 / (m * nu)

# N, bir zaman sabitindeki adım sayısıdır.
def simulasyon(N):
    dt = tau / N
    s = np.arange(10*N + 1) / N
    t = s * tau
    E = np.where(s < 5, E0, 0.0)
    v = np.zeros_like(t)

    # İleri Euler ile hızın güncellenmesi
    for k in range(len(t) - 1):
        ivme = q/m * E[k] - nu * v[k]
        v[k+1] = v[k] + dt * ivme

    # Alan açıkken ve kapalıyken analitik çözüm
    tam = v_ss * (1 - np.exp(-np.minimum(s, 5)))
    tam *= np.exp(-np.maximum(s - 5, 0))
    return t * 1e9, E, v, tam

# Zaman adımının hataya etkisi
fig, axs = plt.subplots(2, 2, figsize=(10, 6))
a, b, c, d = axs.flat
for N in (25, 50, 100):
    t, E, v, tam = simulasyon(N)
    hata = np.abs(v - tam)
    print(1000/N, "ps, en büyük hata (m/s)", hata.max())
    d.plot(t, hata, label=f"{1000/N:g} ps")

# Son döngüde N = 100 ve zaman adımı 10 ps
print("5 ve 10 ns hızları (m/s)", v[500], v[-1])
a.step(t, E, where="post")
a.set(title="(a) Elektrik alanı", ylabel="E (V/m)")
b.plot(t, tam, color="darkorange", label="Analitik")
b.plot(t, v, "o", ms=3, markevery=25, label="Euler")
b.set(title="(b) Sürüklenme hızı", ylabel="v (m/s)")
b.legend()
c.plot(t, 100*v/v_ss, color="seagreen")
c.set(title="(c) Hızın denge hızına oranı", ylabel="Oran (%)")
d.set(title="(d) Mutlak hata", ylabel="Hata (m/s)")
d.legend()
for ax in axs.flat:
    ax.set_xlabel("Zaman (ns)")
    ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("results.png", dpi=220)
plt.show()
