"""2-amaliy mashg‘ulot. 5-misol. Rekurrent qoidadan algoritmga.

Kirish kattaligi x — bosqich raqami.
Hisoblanadigan y — jamg‘arma, ming so‘m.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Rekurrent qoidadan algoritmga. Bosqich raqami berilganda natijani hisoblaydi."""
    s=100
    for _ in range(x):
        s=1.05*s+10
    return s


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 3
    y = hisobla(x)
    print(f"Bosqich raqami: {x:g}")
    print(f"Jamg‘arma, ming so‘m: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nBosqich raqami  |  Jamg‘arma, ming so‘m")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
