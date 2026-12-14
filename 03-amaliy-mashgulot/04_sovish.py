"""3-amaliy mashg‘ulot. 4-misol. Nyutonning sovish qonuni.

Kirish kattaligi x — vaqt, min.
Hisoblanadigan y — harorat, °c.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Nyutonning sovish qonuni. Vaqt, min berilganda natijani hisoblaydi."""
    return 20+60*exp(-log(2)*x/10)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 15
    y = hisobla(x)
    print(f"Vaqt, min: {x:g}")
    print(f"Harorat, °C: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nVaqt, min  |  Harorat, °C")
    for qiymat in [0, 5, 10, 15, 20, 25, 30]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
