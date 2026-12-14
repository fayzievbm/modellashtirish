"""7-amaliy mashg‘ulot, 1-misol. Qisman elastik urilish va energiya yo‘qotilishi.

Kirish x — tiklanish koeffitsiyenti. Natija — birinchi tezlik (m/s) va ikkinchi tezlik (m/s).
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    if not 0 <= x <= 1:
        raise ValueError("Tiklanish koeffitsiyenti [0, 1] da bo‘lishi kerak.")
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 3,2,-1,1,10,5*x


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
    print(f"Ikkinchi tezlik (m/s): {v:.10g}")
    print(f"Impuls (kg·m/s) = {3*u + 2*v:.10g}, ajralish tezligi (m/s) = {v-u:.10g}")
    print(f"Kinetik energiya kamayishi (J) = {25 - (3*u**2 + 2*v**2)/2:.10g}")
    print(f"D = {a*d-b*c:.10g}, Dᵤ = {p*d-b*q:.10g}, Dᵥ = {a*q-p*c:.10g}")
    print(f"Tenglamalar qoldiqlari = {a*u+b*v-p:.3g}, {c*u+d*v-q:.3g}")


if __name__ == "__main__":
    x = 0.6
    print(f"Tiklanish koeffitsiyenti: {x:g}")
    print(f"Birinchi tezlik (m/s): {hisobla(x):.10g}")
    tekshir(x)
    print("\nTiklanish koeffitsiyenti  |  Birinchi tezlik, m/s")
    for qiymat in [0, 0.2, 0.4, 0.6, 0.7, 0.8, 1]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
