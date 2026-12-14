"""8-amaliy mashg‘ulot. 4-misol. Mayatnikning burchak tezlanishi.

Kirish kattaligi x — burchak, gradus.
Hisoblanadigan y — burchak tezlanishi, rad/s².
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Mayatnikning burchak tezlanishi. Burchak, gradus berilganda natijani hisoblaydi."""
    return -9.81*sin(radians(x))/1.5


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 15
    y = hisobla(x)
    print(f"Burchak, gradus: {x:g}")
    print(f"Burchak tezlanishi, rad/s²: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nBurchak, gradus  |  Burchak tezlanishi, rad/s²")
    for qiymat in [-60, -30, 0, 15, 30, 45, 60]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
