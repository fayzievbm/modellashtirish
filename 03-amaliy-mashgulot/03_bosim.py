"""3-amaliy mashg‘ulot. 3-misol. Suv ostidagi ortiqcha bosim.

Kirish kattaligi x — chuqurlik, m.
Hisoblanadigan y — bosim, kpa.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Suv ostidagi ortiqcha bosim. Chuqurlik, m berilganda natijani hisoblaydi."""
    return 1000*9.81*x/1000


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 3
    y = hisobla(x)
    print(f"Chuqurlik, m: {x:g}")
    print(f"Bosim, kPa: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nChuqurlik, m  |  Bosim, kPa")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
