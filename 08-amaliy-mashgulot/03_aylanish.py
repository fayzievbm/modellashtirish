"""8-amaliy mashg‘ulot. 3-misol. Siklik koordinata va impuls momenti.

Kirish kattaligi x — radius, m.
Hisoblanadigan y — burchak tezligi, rad/s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Siklik koordinata va impuls momenti. Radius, m berilganda natijani hisoblaydi."""
    return 9/(2*x*x)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 1.5
    y = hisobla(x)
    print(f"Radius, m: {x:g}")
    print(f"Burchak tezligi, rad/s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nRadius, m  |  Burchak tezligi, rad/s")
    for qiymat in [0.5, 0.75, 1, 1.5, 2, 2.5, 3]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
