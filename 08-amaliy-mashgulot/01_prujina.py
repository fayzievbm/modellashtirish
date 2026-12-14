"""8-amaliy mashg‘ulot. 1-misol. Prujinali tizimning xususiy chastotasi.

Kirish kattaligi x — bikrlik, n/m.
Hisoblanadigan y — burchak chastotasi, rad/s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Prujinali tizimning xususiy chastotasi. Bikrlik, N/m berilganda natijani hisoblaydi."""
    return sqrt(x/2)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 32
    y = hisobla(x)
    print(f"Bikrlik, N/m: {x:g}")
    print(f"Burchak chastotasi, rad/s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nBikrlik, N/m  |  Burchak chastotasi, rad/s")
    for qiymat in [2, 8, 18, 32, 50, 72, 98]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
