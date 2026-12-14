"""9-amaliy mashg‘ulot, 2-misol. Ikki yukning normal chastotalari.

Kirish x — bog‘lovchi bikrlik, N/m. Natija — quyi chastota, rad/s.
Python 3 standart kutubxonasi yetarli.
"""
import math


def F(u, x):
    return (4+x-u**2)*(9+x-2*u**2)-x**2


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    if x < 0:
        raise ValueError("Bog‘lovchi prujina bikrligi manfiy bo‘la olmaydi.")
    a, b = 0, 2.3
    # Bog‘lanish kuchsiz bo‘lsa, yuqori chegarani ikki moda orasiga tushiramiz.
    if F(b, x) > 0:
        b = math.sqrt(4.25)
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
    # z = ω². Kichik ildiz quyi modaga mos keladi.
    s = 17 + 3*x
    z = (s - math.sqrt(s*s - 8*(36 + 13*x))) / 4
    print(f"Quyi chastota kvadrati = {z:.10g}, quyi chastota (rad/s) = {math.sqrt(z):.10g}")


if __name__ == "__main__":
    x = 4
    print(f"Bog‘lovchi bikrlik, N/m: {x:g}")
    print(f"Quyi chastota, rad/s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nBog‘lovchi bikrlik, N/m  |  Quyi chastota, rad/s")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
