"""4-amaliy mashg‘ulot. 1-misol. Ikki nuqta orasidagi eng qisqa yo‘l.

Kirish kattaligi x — gorizontal masofa, m.
Hisoblanadigan y — eng qisqa yo‘l, m.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Ikki nuqta orasidagi eng qisqa yo‘l. Gorizontal masofa, m berilganda natijani hisoblaydi."""
    return sqrt(x*x+9)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 4
    y = hisobla(x)
    print(f"Gorizontal masofa, m: {x:g}")
    print(f"Eng qisqa yo‘l, m: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nGorizontal masofa, m  |  Eng qisqa yo‘l, m")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
