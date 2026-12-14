"""11-amaliy mashg‘ulot, 4-misol. To‘yinuvchi o‘zaro foyda.

Kirish x — ta’sir kuchi. Natija — muvozanat zichligi.
Python 3 standart kutubxonasi yetarli.
"""
import math


def F(u, x):
    return u-1-x*u/(1+u)


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    a, b = 0,4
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
    print(f"Simmetrik yechim u = v = {(x + math.sqrt(x*x + 4)) / 2:.10g}")


if __name__ == "__main__":
    x = 0.8
    print(f"Ta’sir kuchi: {x:g}")
    print(f"Muvozanat zichligi: {hisobla(x):.10g}")
    tekshir(x)
    print("\nTa’sir kuchi  |  Muvozanat zichligi")
    for qiymat in [0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
