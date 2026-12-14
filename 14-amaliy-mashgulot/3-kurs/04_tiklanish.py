"""14-amaliy mashg‘ulot, 4-misol. Faol holatdan chiqishning diskret modeli.

Kirish x — qadam raqami. Natija — faol ulush.
Python 3 standart kutubxonasi yetarli.
"""
import math


def qadam(k, u):
    return .8*u


def ketma_ketlik(n, boshlangich=.4):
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
        sezgirlik *= 0.8
    print(f"Boshlang‘ich qiymatga sezgirlik = {sezgirlik:.10g}")
    aniq = qiymatlar[0] * math.exp(-0.2*x)
    print(f"Aniq ulush = {aniq:.10g}, mutlaq xato = {abs(aniq - qiymatlar[-1]):.10g}")
    yangi = ketma_ketlik(x, qiymatlar[0] * 1.01)[-1]
    print(f"Boshlang‘ich qiymat 1% oshsa, yakuniy qiymat = {yangi:.10g}")
    print(f"Chiziqli baho = {0.01*qiymatlar[0]*sezgirlik:.10g}, haqiqiy siljish = {yangi - qiymatlar[-1]:.10g}")


if __name__ == "__main__":
    x = 6
    print(f"Qadam raqami: {x:g}")
    print(f"Faol ulush: {hisobla(x):.10g}")
    tekshir(x)
    print("\nQadam raqami  |  Faol ulush")
    for qiymat in [0, 2, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
