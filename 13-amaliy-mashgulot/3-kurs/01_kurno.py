"""13-amaliy mashg‘ulot, 1-misol. Kurno duopoliyasida muvozanat.

Kirish x — birinchi xarajat. Natija — birinchi hajm.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 2,1,1,2,100-x,80


def yechim(x):
    a, b, c, d, p, q = sistema(x)
    D = a*d - b*c
    if abs(D) < 1e-13:
        raise ValueError("Sistema yagona yechimga ega emas")
    return (p*d - b*q)/D, (a*q - p*c)/D


def hisobla(x):
    return yechim(x)[0]


def tekshir(x):
    u, v = yechim(x)
    a, b, c, d, p, q = sistema(x)
    print("Ikkinchi noma’lum:", v)
    print("Qoldiqlar:", a*u + b*v - p, c*u + d*v - q)


if __name__ == "__main__":
    x = 25
    print(f"Birinchi xarajat: {x:g}")
    print(f"Birinchi hajm: {hisobla(x):.10g}")
    tekshir(x)
    print("\nBirinchi xarajat  |  Birinchi hajm")
    for qiymat in [10, 15, 20, 25, 30, 35, 40]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
