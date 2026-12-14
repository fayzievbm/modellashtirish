"""3-amaliy mashg‘ulot, 2-misol. Nochiziqli elastiklik qonunini tiklash.

Kirish x — yuk, n. Natija — siljish, cm.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return 1.2*u+.08*u**3-x


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    a, b = 0,5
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
    x = 4
    print(f"Yuk, N: {x:g}")
    print(f"Siljish, cm: {hisobla(x):.10g}")
    tekshir(x)
    print("\nYuk, N  |  Siljish, cm")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
