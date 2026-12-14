"""8-amaliy mashg‘ulot, 2-misol. Siklik koordinata va samarali potensial.

Kirish x — impuls momenti. Natija — muvozanat radiusi.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return 2*u+u**3-x**2/u**3


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    a, b = 0.2,4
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
    print(f"Radial tebranish chastotasi kvadrati = {8 + 6*u*u:.10g}")


if __name__ == "__main__":
    x = 4
    print(f"Impuls momenti: {x:g}")
    print(f"Muvozanat radiusi: {hisobla(x):.10g}")
    tekshir(x)
    print("\nImpuls momenti  |  Muvozanat radiusi")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
