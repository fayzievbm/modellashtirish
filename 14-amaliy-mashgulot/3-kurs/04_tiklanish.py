"""14-amaliy mashg‘ulot, 4-misol. Faol holatdan chiqishning diskret modeli.

Kirish x — qadam raqami. Natija — faol ulush.
Python 3 standart kutubxonasi yetarli.
"""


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
    print("Ketma-ket qiymatlar:", ketma_ketlik(x))
    print("Boshlang‘ich qiymat 1% oshsa:", ketma_ketlik(x, .4*1.01)[-1])


if __name__ == "__main__":
    x = 6
    print(f"Qadam raqami: {x:g}")
    print(f"Faol ulush: {hisobla(x):.10g}")
    tekshir(x)
    print("\nQadam raqami  |  Faol ulush")
    for qiymat in [0, 2, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
