"""8-amaliy mashg‘ulot. 2-misol. Qiya tekislikdagi erkin koordinata.

Kirish kattaligi x — qiyalik, gradus.
Hisoblanadigan y — tezlanish, m/s².
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Qiya tekislikdagi erkin koordinata. Qiyalik, gradus berilganda natijani hisoblaydi."""
    return 9.81*sin(radians(x))


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 30
    y = hisobla(x)
    print(f"Qiyalik, gradus: {x:g}")
    print(f"Tezlanish, m/s²: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nQiyalik, gradus  |  Tezlanish, m/s²")
    for qiymat in [0, 10, 20, 30, 40, 50, 60]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
