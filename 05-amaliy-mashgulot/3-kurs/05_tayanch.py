"""5-amaliy mashg‘ulot, 5-misol. Quvur tirsagidagi tayanch reaksiyalari.

Kirish x — massa sarfi, kg/s. Natija — birinchi yo‘nalishdagi kuch (N) va ikkinchi yo‘nalishdagi kuch (N).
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
    """Grafikda birinchi komponent ishlatiladi. yechim(x) ikkala qiymatni beradi."""
    return yechim(x)[0]


def tekshir(x):
    u, v = yechim(x)
    a, b, c, d, p, q = sistema(x)
    print(f"Ikkinchi yo‘nalishdagi kuch (N): {v:.10g}")
    print(f"Natijaviy kuch (N) = ({u + 0.6*v:.10g}, {0.8*v:.10g})")
    print(f"D = {a*d-b*c:.10g}, Dᵤ = {p*d-b*q:.10g}, Dᵥ = {a*q-p*c:.10g}")
    print(f"Tenglamalar qoldiqlari = {a*u+b*v-p:.3g}, {c*u+d*v-q:.3g}")


if __name__ == "__main__":
    x = 5
    print(f"Massa sarfi, kg/s: {x:g}")
    print(f"Birinchi yo‘nalishdagi kuch (N): {hisobla(x):.10g}")
    tekshir(x)
    print("\nMassa sarfi, kg/s  |  Birinchi kuch, N")
    for qiymat in [2, 3, 4, 5, 6, 7, 8]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
