"""16-amaliy mashg‘ulot, 4-misol. Issiqlik tenglamasi uchun oshkormas sxema.

Kirish x — to‘r parametri. Natija — birinchi harorat (°C) va ikkinchi harorat (°C).
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    if x < 0:
        raise ValueError("To‘r parametri manfiy bo‘la olmaydi.")
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 1+2*x,-x,-x,1+2*x,90,30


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
    print("Chegara haroratlari bilan birga [0, 90] °C oralig‘ida:", 0 <= min(u, v) <= max(u, v) <= 90)
    print(f"D = {a*d-b*c:.10g}, Dᵤ = {p*d-b*q:.10g}, Dᵥ = {a*q-p*c:.10g}")
    print(f"Tenglamalar qoldiqlari = {a*u+b*v-p:.3g}, {c*u+d*v-q:.3g}")


if __name__ == "__main__":
    x = 0.4
    print(f"To‘r parametri: {x:g}")
    print(f"Birinchi harorat (°C): {hisobla(x):.10g}")
    tekshir(x)
    print("\nTo‘r parametri  |  Birinchi tugun, °C")
    for qiymat in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
