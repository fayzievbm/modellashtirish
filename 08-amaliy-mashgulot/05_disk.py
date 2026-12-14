"""8-amaliy mashg‘ulot. 5-misol. Dumalashda energiya integrali.

Kirish kattaligi x — balandlik, m.
Hisoblanadigan y — markaz tezligi, m/s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Dumalashda energiya integrali. Balandlik, m berilganda natijani hisoblaydi."""
    return sqrt(4*9.81*x/3)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 0.3
    y = hisobla(x)
    print(f"Balandlik, m: {x:g}")
    print(f"Markaz tezligi, m/s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nBalandlik, m  |  Markaz tezligi, m/s")
    for qiymat in [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
