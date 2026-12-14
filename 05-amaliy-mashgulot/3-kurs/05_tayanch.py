"""5-amaliy mashg‘ulot, 5-misol. Quvur tirsagidagi tayanch reaksiyalari.

Kirish x — massa sarfi, kg/s. Natija — birinchi kuch, n.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 1,.6,0,.8,-4*x,3*x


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
    x = 5
    print(f"Massa sarfi, kg/s: {x:g}")
    print(f"Birinchi kuch, N: {hisobla(x):.10g}")
    tekshir(x)
    print("\nMassa sarfi, kg/s  |  Birinchi kuch, N")
    for qiymat in [2, 3, 4, 5, 6, 7, 8]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
