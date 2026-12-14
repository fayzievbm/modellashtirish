"""15-amaliy mashg‘ulot, 4-misol. Relaksatsiya vaqtini tajribadan tiklash.

Kirish x — qoldiq ulush. Natija — vaqt doimiysi, s.
Python 3 standart kutubxonasi yetarli.
"""
import math


def F(u, x):
    return math.exp(-6/u)-x


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    if not 0 < x < 1:
        raise ValueError("Qoldiq ulush 0 va 1 orasida bo‘lishi kerak.")
    a, b = 0.5, 25
    while F(a, x) > 0:
        a /= 2
    while F(b, x) < 0:
        b *= 2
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
    print(f"Logarifmik formuladan vaqt doimiysi (s) = {-6 / math.log(x):.10g}")


if __name__ == "__main__":
    x = 0.45
    print(f"Qoldiq ulush: {x:g}")
    print(f"Vaqt doimiysi, s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nQoldiq ulush  |  Vaqt doimiysi, s")
    for qiymat in [0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
