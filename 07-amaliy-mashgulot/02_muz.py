"""7-amaliy mashg‘ulot. 2-misol. Muz ustida ikki sportchi.

Kirish kattaligi x — birinchi tezlik, m/s.
Hisoblanadigan y — ikkinchi tezlik, m/s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Muz ustida ikki sportchi. Birinchi tezlik, m/s berilganda natijani hisoblaydi."""
    return -60*x/75


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 1.5
    y = hisobla(x)
    print(f"Birinchi tezlik, m/s: {x:g}")
    print(f"Ikkinchi tezlik, m/s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nBirinchi tezlik, m/s  |  Ikkinchi tezlik, m/s")
    for qiymat in [0, 0.5, 1, 1.5, 2, 2.5, 3]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
