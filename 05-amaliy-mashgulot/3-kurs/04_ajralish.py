"""5-amaliy mashg‘ulot, 4-misol. Tarmoqlangan quvurda sarf taqsimoti.

Kirish x — kirish, l/s. Natija — birinchi sarf, l/s.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return 2*u**2+u-3*(x-u)**2


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    if x < 0:
        raise ValueError("Umumiy sarf manfiy bo‘la olmaydi.")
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
    v = x - u
    print(f"Ikkinchi tarmoq sarfi (l/s) = {v:.10g}")
    print(f"Bosim yo‘qotishlari (kPa) = {2*u*u + u:.10g} va {3*v*v:.10g}")


if __name__ == "__main__":
    x = 6
    print(f"Kirish, l/s: {x:g}")
    print(f"Birinchi sarf, l/s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nKirish, l/s  |  Birinchi sarf, l/s")
    for qiymat in [3, 4, 5, 6, 7, 8, 9]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
