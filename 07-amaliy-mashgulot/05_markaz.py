"""7-amaliy mashg‘ulot. 5-misol. Massalar markazi harakati.

Kirish kattaligi x — vaqt, s.
Hisoblanadigan y — markaz koordinatasi, m.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Massalar markazi harakati. Vaqt, s berilganda natijani hisoblaydi."""
    return 6+x


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 3
    y = hisobla(x)
    print(f"Vaqt, s: {x:g}")
    print(f"Markaz koordinatasi, m: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nVaqt, s  |  Markaz koordinatasi, m")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
