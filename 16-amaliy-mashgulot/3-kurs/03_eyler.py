"""16-amaliy mashg‘ulot, 3-misol. Oshkor sxemada nomanfiylik va tebranish.

Kirish x — qadam raqami. Natija — diskret qiymat.
Python 3 standart kutubxonasi yetarli.
"""
import math


def qadam(k, u):
    return u+.3*(4-6*u)


def ketma_ketlik(n, boshlangich=2):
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
        sezgirlik *= 1 - 6 * 0.3
    print(f"Boshlang‘ich qiymatga sezgirlik = {sezgirlik:.10g}")
    t = 0.3 * x
    aniq = (2 + 4 * math.exp(-6*t)) / 3
    print(f"t = {t:.10g}, aniq yechim = {aniq:.10g}, mutlaq xato = {abs(aniq - qiymatlar[-1]):.10g}")
    if min(qiymatlar) < 0:
        print("Qadam 1/6 dan katta. Sxema barqaror, lekin nomanfiylik buzilgan.")
    yangi = ketma_ketlik(x, qiymatlar[0] * 1.01)[-1]
    print(f"Boshlang‘ich qiymat 1% oshsa, yakuniy qiymat = {yangi:.10g}")
    print(f"Chiziqli baho = {0.01*qiymatlar[0]*sezgirlik:.10g}, haqiqiy siljish = {yangi - qiymatlar[-1]:.10g}")


if __name__ == "__main__":
    x = 3
    print(f"Qadam raqami: {x:g}")
    print(f"Diskret qiymat: {hisobla(x):.10g}")
    tekshir(x)
    print("\nQadam raqami  |  Diskret qiymat")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
