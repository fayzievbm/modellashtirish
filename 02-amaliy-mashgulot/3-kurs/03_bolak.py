"""2-amaliy mashg‘ulot, 3-misol. Bo‘lakli tarifning uzluksizligi.

Kirish x — chegara, m³. Natija — ikkinchi stavka, ming so‘m/m³.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 12-x,x,0,3,51,9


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
    x = 7
    print(f"Chegara, m³: {x:g}")
    print(f"Ikkinchi stavka, ming so‘m/m³: {hisobla(x):.10g}")
    tekshir(x)
    print("\nChegara, m³  |  Ikkinchi stavka, ming so‘m/m³")
    for qiymat in [4, 5, 6, 7, 8, 9, 10]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
