"""14-amaliy mashg‘ulot, 3-misol. Yakuniy holatning oshkormas tenglamasi.

Kirish x — boshlang‘ich moyil ulush. Natija — yakuniy moyil ulush.
Python 3 standart kutubxonasi yetarli.
"""
from math import log


def F(u, x):
    return log(u/x)+3*(1-u)


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    a, b = .001,.09
    if F(a, x) * F(b, x) > 0:
        raise ValueError("Ildiz uchun boshqa oraliq tanlang")
    for _ in range(n):
        c = (a + b) / 2
        if F(a, x) * F(c, x) <= 0:
            b = c
        else:
            a = c
    return (a + b) / 2


def hisobla(x):
    return tenglama(x)


def tekshir(x):
    u = hisobla(x)
    print("Tenglama qoldig‘i:", F(u, x))
    print("10 va 20 qadam:", tenglama(x, 10), tenglama(x, 20))


if __name__ == "__main__":
    x = 0.9
    print(f"Boshlang‘ich moyil ulush: {x:g}")
    print(f"Yakuniy moyil ulush: {hisobla(x):.10g}")
    tekshir(x)
    print("\nBoshlang‘ich moyil ulush  |  Yakuniy moyil ulush")
    for qiymat in [0.7, 0.77, 0.84, 0.9, 0.93, 0.96, 0.99]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
