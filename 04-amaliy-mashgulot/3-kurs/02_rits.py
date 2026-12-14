"""4-amaliy mashg‘ulot, 2-misol. Rits usulida ikkita erkin parametr.

Kirish x — yuk parametri. Natija — birinchi koeffitsiyent u va ikkinchi koeffitsiyent v.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 1/3,1/6,1/6,2/15,x/12,x/20


def yechim(x):
    a, b, c, d, p, q = sistema(x)
    D = a*d - b*c
    if abs(D) < 1e-13:
        raise ValueError("Sistema yagona yechimga ega emas")
    return (p*d - b*q)/D, (a*q - p*c)/D


def hisobla(x):
    """Grafikda birinchi komponent ishlatiladi. yechim(x) ikkala qiymatni beradi."""
    return yechim(x)[0]


def tekshir(x):
    u, v = yechim(x)
    a, b, c, d, p, q = sistema(x)
    print(f"Ikkinchi koeffitsiyent v: {v:.10g}")
    # Minimumda bikrlik matritsasi bilan topilgan kvadratik shakl yuk ishiga teng.
    print(f"J minimumi = {-0.5 * (p*u + q*v):.10g}")
    print(f"D = {a*d-b*c:.10g}, Dᵤ = {p*d-b*q:.10g}, Dᵥ = {a*q-p*c:.10g}")
    print(f"Tenglamalar qoldiqlari = {a*u+b*v-p:.3g}, {c*u+d*v-q:.3g}")


if __name__ == "__main__":
    x = 4
    print(f"Yuk parametri: {x:g}")
    print(f"Birinchi koeffitsiyent u: {hisobla(x):.10g}")
    tekshir(x)
    print("\nYuk parametri  |  Birinchi koeffitsiyent")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
