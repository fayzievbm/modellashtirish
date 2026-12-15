"""10-amaliy mashg‘ulot, 5-misol. Diskret logistikada barqarorlik yo‘qolishi.

Kirish x — yil tartibi. Natija — kutiladigan son.
Python 3 standart kutubxonasi yetarli.
"""
from math import sqrt

R = 2.3
K = 500


def qadam(k, u):
    """Bir yillik o‘zgarish. Modelda koeffitsiyentlar yilga bog‘liq emas."""
    return u + R * u * (1 - u / K)


def hosila(u):
    return 1 + R * (1 - 2 * u / K)


def ikki_davr():
    """g(g(N)) = N tenglamasining muvozanatdan farqli ikkita ildizi."""
    if R <= 2:
        raise ValueError("Ikkita turli qiymatdan iborat sikl uchun r > 2 kerak.")
    d = sqrt((R + 2) * (R - 2))
    return K * (R + 2 - d) / (2 * R), K * (R + 2 + d) / (2 * R)


def ketma_ketlik(n, boshlangich=100):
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
        sezgirlik *= hosila(u)
    print(f"Boshlang‘ich qiymatga sezgirlik = {sezgirlik:.10g}")
    print(f"Sig‘imdan og‘ish = {qiymatlar[-1] - K:.10g}")
    print(f"Sig‘imdagi hosila g′(K) = {hosila(K):.10g}")
    if abs(hosila(K)) > 1:
        print("Sig‘imdagi muvozanat beqaror.")
    elif abs(hosila(K)) < 1:
        print("Sig‘imdagi muvozanat asimptotik barqaror.")
    else:
        print("Chiziqli tahlilning o‘zi yetarli emas.")
    if R > 2:
        a, b = ikki_davr()
        kopaytma = hosila(a) * hosila(b)
        print(f"Ikki davrli sikl qiymatlari = {a:.10g} va {b:.10g}")
        print(f"Ikki qadamdagi hosila g′(a)g′(b) = {kopaytma:.10g}")
        if abs(kopaytma) < 1:
            print("Ikki davrli sikl asimptotik barqaror.")
    yangi = ketma_ketlik(x, qiymatlar[0] * 1.01)[-1]
    print(f"Boshlang‘ich qiymat 1% oshsa, yakuniy qiymat = {yangi:.10g}")
    print(f"Chiziqli baho = {0.01*qiymatlar[0]*sezgirlik:.10g}, haqiqiy siljish = {yangi - qiymatlar[-1]:.10g}")


if __name__ == "__main__":
    x = 6
    print(f"Yil tartibi: {x:g}")
    print(f"Kutiladigan son: {hisobla(x):.10g}")
    tekshir(x)
    print("\nYil tartibi  |  Kutiladigan son")
    for qiymat in range(13):
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
