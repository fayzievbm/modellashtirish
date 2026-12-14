"""7-amaliy mashg‘ulot, 5-misol. Takroriy qaytishlarda tezlik xaritasi.

Kirish x — urilish raqami. Natija — tezlik moduli, m/s.
Python 3 standart kutubxonasi yetarli.
"""


def qadam(k, u):
    return .9*u/(1+.03*u)


def ketma_ketlik(n, boshlangich=8):
    if int(n) != n or n < 0:
        raise ValueError("Qadam soni manfiy bo‘lmagan butun son bo‘lsin")
    u = [boshlangich]
    for k in range(int(n)):
        u.append(qadam(k, u[-1]))
    return u


def hisobla(x):
    return ketma_ketlik(x)[-1]


def tekshir(x):
    qiymatlar = ketma_ketlik(x)
    print("Ketma-ket qiymatlar:", [round(u, 10) for u in qiymatlar])
    # Zanjir qoidasi. Boshlang‘ich qiymatga nisbatan sezgirlik s₀ = 1.
    sezgirlik = 1.0
    for u in qiymatlar[:-1]:
        sezgirlik *= 0.9 / (1 + 0.03*u)**2
    print(f"Boshlang‘ich qiymatga sezgirlik = {sezgirlik:.10g}")
    if x > 0:
        print(f"Ketma-ket ikki balandlik nisbati = {(qiymatlar[-1] / qiymatlar[-2])**2:.10g}")
    yangi = ketma_ketlik(x, qiymatlar[0] * 1.01)[-1]
    print(f"Boshlang‘ich qiymat 1% oshsa, yakuniy qiymat = {yangi:.10g}")
    print(f"Chiziqli baho = {0.01*qiymatlar[0]*sezgirlik:.10g}, haqiqiy siljish = {yangi - qiymatlar[-1]:.10g}")


if __name__ == "__main__":
    x = 3
    print(f"Urilish raqami: {x:g}")
    print(f"Tezlik moduli, m/s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nUrilish raqami  |  Tezlik moduli, m/s")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
