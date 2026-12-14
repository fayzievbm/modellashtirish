"""3-amaliy mashg‘ulot, 2-misol. Nochiziqli elastiklik qonunini tiklash.

Kirish x — yuk, N. Natija — siljish, cm.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return 1.2*u+.08*u**3-x


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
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
    print(f"Tenglama qoldig‘i F(u, x) = {F(u, x):.4g}")
    print(f"Ikkiga bo‘lish usuli, u₁₀ = {tenglama(x, 10):.10g}, u₂₀ = {tenglama(x, 20):.12g}")
    print(f"Urinma bikrlik (N/cm) = {1.2 + 0.24 * u**2:.10g}")
    print(f"Chiziqli model bo‘yicha siljish (cm) = {x / 1.2:.10g}")


if __name__ == "__main__":
    x = 4
    print(f"Yuk, N: {x:g}")
    print(f"Siljish, cm: {hisobla(x):.10g}")
    tekshir(x)
    print("\nYuk, N  |  Siljish, cm")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
