"""6-amaliy mashg‘ulot, 5-misol. Ikki tugunli devor va ichki manba.

Kirish x — manba, W. Natija — birinchi harorat (°C) va ikkinchi harorat (°C).
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 5,-2,-2,6,240+x,80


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
    kirish, chiqish = 3 * (80 - u), 4 * (v - 20)
    print(f"Chapdan kirim (W) = {kirish:.10g}, o‘ngdan chiqim (W) = {chiqish:.10g}")
    print(f"Oqimlar farqi (W) = {chiqish - kirish:.10g}")
    print(f"D = {a*d-b*c:.10g}, Dᵤ = {p*d-b*q:.10g}, Dᵥ = {a*q-p*c:.10g}")
    print(f"Tenglamalar qoldiqlari = {a*u+b*v-p:.3g}, {c*u+d*v-q:.3g}")


if __name__ == "__main__":
    x = 12
    print(f"Manba, W: {x:g}")
    print(f"Birinchi harorat (°C): {hisobla(x):.10g}")
    tekshir(x)
    print("\nManba, W  |  Birinchi tugun, °C")
    for qiymat in [0, 4, 8, 12, 16, 20, 24]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
