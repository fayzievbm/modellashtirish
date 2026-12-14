"""9-amaliy mashg‘ulot. 2-misol. Ikki parallel prujina.

Kirish kattaligi x — ikkinchi bikrlik, n/m.
Hisoblanadigan y — umumiy bikrlik, n/m.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Ikki parallel prujina. Ikkinchi bikrlik, N/m berilganda natijani hisoblaydi."""
    return 120+x


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 80
    y = hisobla(x)
    print(f"Ikkinchi bikrlik, N/m: {x:g}")
    print(f"Umumiy bikrlik, N/m: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nIkkinchi bikrlik, N/m  |  Umumiy bikrlik, N/m")
    for qiymat in [20, 40, 60, 80, 100, 120, 140]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
