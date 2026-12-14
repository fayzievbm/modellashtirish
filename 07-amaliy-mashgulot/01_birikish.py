"""7-amaliy mashg‘ulot. 1-misol. Ikki aravachaning birikishi.

Kirish kattaligi x — birinchi tezlik, m/s.
Hisoblanadigan y — umumiy tezlik, m/s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Ikki aravachaning birikishi. Birinchi tezlik, m/s berilganda natijani hisoblaydi."""
    return 3*x/5


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 4
    y = hisobla(x)
    print(f"Birinchi tezlik, m/s: {x:g}")
    print(f"Umumiy tezlik, m/s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nBirinchi tezlik, m/s  |  Umumiy tezlik, m/s")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
