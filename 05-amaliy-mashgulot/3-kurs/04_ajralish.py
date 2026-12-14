"""5-amaliy mashg‘ulot, 4-misol. Tarmoqlangan quvurda sarf taqsimoti.

Kirish x — kirish, l/s. Natija — birinchi sarf, l/s.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return 2*u**2+u-3*(x-u)**2


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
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
    print("Tenglama qoldig‘i:", F(u, x))
    print("10 va 20 qadam:", tenglama(x, 10), tenglama(x, 20))


if __name__ == "__main__":
    x = 6
    print(f"Kirish, l/s: {x:g}")
    print(f"Birinchi sarf, l/s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nKirish, l/s  |  Birinchi sarf, l/s")
    for qiymat in [3, 4, 5, 6, 7, 8, 9]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
