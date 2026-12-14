"""16-amaliy mashg‘ulot, 2-misol. Qatlamli materialning samarali o‘tkazuvchanligi.

Kirish x — birinchi ulush. Natija — o‘tkazuvchanlik, w/(m·k).
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return 1/u-x/2-(1-x)/8


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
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
    print("Tenglama qoldig‘i:", F(u, x))
    print("10 va 20 qadam:", tenglama(x, 10), tenglama(x, 20))


if __name__ == "__main__":
    x = 0.4
    print(f"Birinchi ulush: {x:g}")
    print(f"O‘tkazuvchanlik, W/(m·K): {hisobla(x):.10g}")
    tekshir(x)
    print("\nBirinchi ulush  |  O‘tkazuvchanlik, W/(m·K)")
    for qiymat in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
