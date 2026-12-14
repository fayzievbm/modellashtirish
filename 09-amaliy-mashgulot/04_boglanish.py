"""9-amaliy mashg‘ulot. 4-misol. Bog‘langan yuklarning qarama-qarshi tebranishi.

Kirish kattaligi x — bog‘lovchi bikrlik, n/m.
Hisoblanadigan y — chastota, rad/s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Bog‘langan yuklarning qarama-qarshi tebranishi. Bog‘lovchi bikrlik, N/m berilganda natijani hisoblaydi."""
    return sqrt(8+2*x)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 6
    y = hisobla(x)
    print(f"Bog‘lovchi bikrlik, N/m: {x:g}")
    print(f"Chastota, rad/s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nBog‘lovchi bikrlik, N/m  |  Chastota, rad/s")
    for qiymat in [0, 2, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
