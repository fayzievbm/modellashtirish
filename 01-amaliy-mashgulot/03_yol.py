"""1-amaliy mashg‘ulot. 3-misol. Safar vaqti va majburiy tanaffus.

Kirish kattaligi x — tezlik, km/h.
Hisoblanadigan y — umumiy vaqt, min.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Safar vaqti va majburiy tanaffus. Tezlik, km/h berilganda natijani hisoblaydi."""
    return 60*120/x+15


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 60
    y = hisobla(x)
    print(f"Tezlik, km/h: {x:g}")
    print(f"Umumiy vaqt, min: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nTezlik, km/h  |  Umumiy vaqt, min")
    for qiymat in [30, 40, 50, 60, 70, 80, 90]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")
