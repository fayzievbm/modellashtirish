"""5-amaliy mashg‘ulot. 4-misol. Suv oqimining plastinaga ta’siri.

Kirish kattaligi x — tezlik, m/s.
Hisoblanadigan y — normal kuch, n.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Suv oqimining plastinaga ta’siri. Tezlik, m/s berilganda natijani hisoblaydi."""
    return 1000*0.0005*x*x


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 4
    y = hisobla(x)
    print(f"Tezlik, m/s: {x:g}")
    print(f"Normal kuch, N: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nTezlik, m/s  |  Normal kuch, N")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
