"""1-amaliy mashg‘ulot, 3-misol. Vaqt cheklovidan tezlikni tiklash.

Kirish x — yo‘l vaqti, soat. Natija — tezlik, km/soat.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return 80/u+60/(u-10)+0.25-x


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    a, b = 15,140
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
    x = 2.75
    print(f"Yo‘l vaqti, soat: {x:g}")
    print(f"Tezlik, km/soat: {hisobla(x):.10g}")
    tekshir(x)
    print("\nYo‘l vaqti, soat  |  Tezlik, km/soat")
    for qiymat in [2, 2.25, 2.5, 2.75, 3, 3.25, 3.5]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
