"""2-amaliy mashg‘ulot. 1-misol. Stadion bo‘ylab tarqalgan to‘lqin.

Kirish kattaligi x — qator raqami.
Hisoblanadigan y — kechikish, s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Stadion bo‘ylab tarqalgan to‘lqin. Qator raqami berilganda natijani hisoblaydi."""
    t=0
    for _ in range(x-1):
        t+=0.4
    return t


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 7
    y = hisobla(x)
    print(f"Qator raqami: {x:g}")
    print(f"Kechikish, s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nQator raqami  |  Kechikish, s")
    for qiymat in [1, 3, 5, 7, 9, 11, 13]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
