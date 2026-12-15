"""2-amaliy mashg‘ulot, 2-misol. Kvadratik kalibrlashdan teskari xaritaga.

Kirish x — signal, V. Natija — harorat, °C.
Python 3 standart kutubxonasi yetarli.
"""
import math


def F(u, x):
    return 1 + 0.04*u + 0.0004*u*u - x


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    a, b = 0, 110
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
    print(f"20 ta bo‘lishdan so‘ng xato chegarasi (°C) = {110 / 2**21:.4g}")
    print(f"Teskari formula bo‘yicha harorat (°C) = {50 * (math.sqrt(x) - 1):.10g}")


if __name__ == "__main__":
    x = 6
    print(f"Signal, V: {x:g}")
    print(f"Harorat, °C: {hisobla(x):.10g}")
    tekshir(x)
    print("\nSignal, V  |  Harorat, °C")
    for qiymat in [3, 4, 5, 6, 7, 8, 9]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
