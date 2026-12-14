"""4-amaliy mashg‘ulot, 1-misol. Ferma prinsipi va sinish nuqtasi.

Kirish x — masofa, m. Natija — kesishish joyi, m.
Python 3 standart kutubxonasi yetarli.
"""
from math import sqrt


def F(u, x):
    return u/(2*sqrt(4+u*u))-(x-u)/(3*sqrt(9+(x-u)**2))


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    a, b = 0,x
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
    x = 5
    print(f"Masofa, m: {x:g}")
    print(f"Kesishish joyi, m: {hisobla(x):.10g}")
    tekshir(x)
    print("\nMasofa, m  |  Kesishish joyi, m")
    for qiymat in [2, 3, 4, 5, 6, 7, 8]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
