"""6-amaliy mashg‘ulot, 4-misol. O‘zgaruvchan issiqlik o‘tkazuvchanlik.

Kirish x — quvvat, W. Natija — issiq uch, °C.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return (u-20)+.005*(u-20)**2-10*x


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    a, b = 20,180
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
    print(f"O‘zgarmas o‘tkazuvchanlik modeli (°C) = {20 + 10*x:.10g}")
    print(f"Modellar farqi (°C) = {20 + 10*x - u:.10g}")


if __name__ == "__main__":
    x = 5
    print(f"Quvvat, W: {x:g}")
    print(f"Issiq uch, °C: {hisobla(x):.10g}")
    tekshir(x)
    print("\nQuvvat, W  |  Issiq uch, °C")
    for qiymat in [2, 3, 4, 5, 6, 7, 8]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
