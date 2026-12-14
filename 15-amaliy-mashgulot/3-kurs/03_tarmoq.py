"""15-amaliy mashg‘ulot, 3-misol. Issiqlik va elektr tarmoqlarida tugun usuli.

Kirish x — bog‘lanish, W/K. Natija — birinchi harorat (°C) va ikkinchi harorat (°C).
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    if x < 0:
        raise ValueError("Tugunlararo o‘tkazuvchanlik manfiy bo‘la olmaydi.")
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 3+x,-x,-x,2+x,270,40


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
    print(f"Ikkinchi harorat (°C): {v:.10g}")
    print(f"Statsionar issiqlik oqimi (W) = {x*(u-v):.10g}")
    print(f"D = {a*d-b*c:.10g}, Dᵤ = {p*d-b*q:.10g}, Dᵥ = {a*q-p*c:.10g}")
    print(f"Tenglamalar qoldiqlari = {a*u+b*v-p:.3g}, {c*u+d*v-q:.3g}")


if __name__ == "__main__":
    x = 2
    print(f"Bog‘lanish, W/K: {x:g}")
    print(f"Birinchi harorat (°C): {hisobla(x):.10g}")
    tekshir(x)
    print("\nBog‘lanish, W/K  |  Birinchi harorat, °C")
    for qiymat in [0.5, 1, 1.5, 2, 2.5, 3, 3.5]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
