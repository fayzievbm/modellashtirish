"""6-amaliy mashg‘ulot, 4-misol. O‘zgaruvchan issiqlik o‘tkazuvchanlik.

Kirish x — quvvat, w. Natija — issiq uch, °c.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return (u-20)+.005*(u-20)**2-10*x


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    a, b = 20,180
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
    print(f"Quvvat, W: {x:g}")
    print(f"Issiq uch, °C: {hisobla(x):.10g}")
    tekshir(x)
    print("\nQuvvat, W  |  Issiq uch, °C")
    for qiymat in [2, 3, 4, 5, 6, 7, 8]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
