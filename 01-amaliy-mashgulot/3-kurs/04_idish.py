"""1-amaliy mashg‘ulot, 4-misol. Silindrik idishning optimal shakli.

Kirish x — hajm, litr. Natija — radius, dm.
Python 3 standart kutubxonasi yetarli.
"""
import math


def F(u, x):
    return 4*math.pi*u-2*x/u**2


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    if x <= 0:
        raise ValueError("Silindr hajmi musbat bo‘lishi kerak.")
    a, b = 0.2,2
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
    h = x / (math.pi * u**2)
    print(f"Balandlik (dm) = {h:.10g}, h/u = {h / u:.10g}, u/h = {u / h:.10g}")


if __name__ == "__main__":
    x = 4
    print(f"Hajm, litr: {x:g}")
    print(f"Radius, dm: {hisobla(x):.10g}")
    tekshir(x)
    print("\nHajm, litr  |  Radius, dm")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
