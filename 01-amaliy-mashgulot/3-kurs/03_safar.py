"""1-amaliy mashg‘ulot, 3-misol. Vaqt cheklovidan tezlikni tiklash.

Kirish x — yo‘l vaqti, soat. Natija — tezlik, km/soat.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return 80/u+60/(u-10)+0.25-x


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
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
    print(f"Tenglama qoldig‘i F(u, x) = {F(u, x):.4g}")
    print(f"Ikkiga bo‘lish usuli, u₁₀ = {tenglama(x, 10):.10g}, u₂₀ = {tenglama(x, 20):.12g}")
    print(f"Tanaffussiz vaqt (soat) = {80 / u + 60 / (u - 10):.10g}")


if __name__ == "__main__":
    x = 2.75
    print(f"Yo‘l vaqti, soat: {x:g}")
    print(f"Tezlik, km/soat: {hisobla(x):.10g}")
    tekshir(x)
    print("\nYo‘l vaqti, soat  |  Tezlik, km/soat")
    for qiymat in [2, 2.25, 2.5, 2.75, 3, 3.25, 3.5]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
