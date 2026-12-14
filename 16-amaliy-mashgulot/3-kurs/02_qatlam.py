"""16-amaliy mashg‘ulot, 2-misol. Qatlamli materialning samarali o‘tkazuvchanligi.

Kirish x — birinchi ulush. Natija — o‘tkazuvchanlik, W/(m·K).
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return 1/u-x/2-(1-x)/8


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    if not 0 <= x <= 1:
        raise ValueError("Birinchi qatlam ulushi [0, 1] oraliqda bo‘lsin.")
    a, b = 0.5,10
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
    parallel = 2*x + 8*(1-x)
    print(f"Parallel holda o‘tkazuvchanlik (W/(m·K)) = {parallel:.10g}, farq = {parallel - u:.10g}")


if __name__ == "__main__":
    x = 0.4
    print(f"Birinchi ulush: {x:g}")
    print(f"O‘tkazuvchanlik, W/(m·K): {hisobla(x):.10g}")
    tekshir(x)
    print("\nBirinchi ulush  |  O‘tkazuvchanlik, W/(m·K)")
    for qiymat in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
