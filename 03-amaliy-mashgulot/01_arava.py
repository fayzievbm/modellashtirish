"""3-amaliy mashg‘ulot. 1-misol. Aravachaga ta’sir qiluvchi kuchlar.

Kirish kattaligi x — vaqt, s.
Hisoblanadigan y — tezlik, m/s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Aravachaga ta’sir qiluvchi kuchlar. Vaqt, s berilganda natijani hisoblaydi."""
    return 1+(14-6)*x/4


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 3
    y = hisobla(x)
    print(f"Vaqt, s: {x:g}")
    print(f"Tezlik, m/s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nVaqt, s  |  Tezlik, m/s")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
