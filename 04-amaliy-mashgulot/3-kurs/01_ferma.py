"""4-amaliy mashg‘ulot, 1-misol. Ferma prinsipi va sinish nuqtasi.

Kirish x — masofa, m. Natija — kesishish joyi, m.
Python 3 standart kutubxonasi yetarli.
"""
import math


def F(u, x):
    return u/(2*math.sqrt(4+u*u))-(x-u)/(3*math.sqrt(9+(x-u)**2))


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    a, b = 0,x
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
    vaqt = math.hypot(2, u) / 2 + math.hypot(3, x - u) / 3
    print(f"Eng qisqa vaqt (s) = {vaqt:.10g}")


if __name__ == "__main__":
    x = 5
    print(f"Masofa, m: {x:g}")
    print(f"Kesishish joyi, m: {hisobla(x):.10g}")
    tekshir(x)
    print("\nMasofa, m  |  Kesishish joyi, m")
    for qiymat in [2, 3, 4, 5, 6, 7, 8]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
