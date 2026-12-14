"""9-amaliy mashg‘ulot. 1-misol. Kichik tebranishli mayatnik.

Kirish kattaligi x — uzunlik, m.
Hisoblanadigan y — davr, s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Kichik tebranishli mayatnik. Uzunlik, m berilganda natijani hisoblaydi."""
    return 2*pi*sqrt(x/9.81)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 1
    y = hisobla(x)
    print(f"Uzunlik, m: {x:g}")
    print(f"Davr, s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nUzunlik, m  |  Davr, s")
    for qiymat in [0.25, 0.5, 0.75, 1, 1.25, 1.5, 2]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
