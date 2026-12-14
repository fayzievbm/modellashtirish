"""10-amaliy mashg‘ulot, 4-misol. Uch kuzatuvdan muhit sig‘imini tiklash.

Kirish x — oxirgi kuzatuv. Natija — sig‘im.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return 10000*((1/150-1/u)**2-(1/100-1/u)*(1/x-1/u))


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    a, b = 225,1050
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
    x = 210
    print(f"Oxirgi kuzatuv: {x:g}")
    print(f"Sig‘im: {hisobla(x):.10g}")
    tekshir(x)
    print("\nOxirgi kuzatuv  |  Sig‘im")
    for qiymat in [195, 200, 205, 210, 215, 217, 219]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
