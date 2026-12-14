"""4-amaliy mashg‘ulot, 5-misol. Nochiziqli diskret energiya.

Kirish x — tashqi yuk. Natija — optimal siljish.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return u**3+3*u-x


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    a, b = 0,3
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
    print(f"Minimal energiya = {u**4 / 4 + 1.5 * u**2 - x*u:.10g}")


if __name__ == "__main__":
    x = 4
    print(f"Tashqi yuk: {x:g}")
    print(f"Optimal siljish: {hisobla(x):.10g}")
    tekshir(x)
    print("\nTashqi yuk  |  Optimal siljish")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
