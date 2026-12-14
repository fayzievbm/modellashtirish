"""9-amaliy mashg‘ulot, 2-misol. Ikki yukning normal chastotalari.

Kirish x — bog‘lovchi bikrlik, n/m. Natija — quyi chastota, rad/s.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return (4+x-u**2)*(9+x-2*u**2)-x**2


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    a, b = 0,2.3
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
    print(f"Bog‘lovchi bikrlik, N/m: {x:g}")
    print(f"Quyi chastota, rad/s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nBog‘lovchi bikrlik, N/m  |  Quyi chastota, rad/s")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
