"""4-amaliy mashg‘ulot. 5-misol. Diskret variatsion masala.

Kirish kattaligi x — o‘ng chegara.
Hisoblanadigan y — optimal tugun.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Diskret variatsion masala. O‘ng chegara berilganda natijani hisoblaydi."""
    return (2+x)/2


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 6
    y = hisobla(x)
    print(f"O‘ng chegara: {x:g}")
    print(f"Optimal tugun: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nO‘ng chegara  |  Optimal tugun")
    for qiymat in [0, 2, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
