"""9-amaliy mashg‘ulot, 5-misol. Kuzatuvlardan so‘nish sur’atini baholash.

Kirish x — vaqt, s. Natija — logarifmik amplituda.
Python 3 standart kutubxonasi yetarli.
"""


DATA = [(0,2.31),(1,2.07),(2,1.92),(3,1.66),(4,1.52)]


def belgi(t):
    return t


def mosla(data):
    """Kichik kvadratlar usuli. Belgini o‘rtacha qiymatga nisbatan markazlaymiz."""
    z = [belgi(t) for t, y in data]
    y = [v for t, v in data]
    zm, ym = sum(z)/len(z), sum(y)/len(y)
    b = sum((r-zm)*(v-ym) for r, v in zip(z, y))/sum((r-zm)**2 for r in z)
    return ym-b*zm, b


def hisobla(x):
    a, b = mosla(DATA)
    return a + b*belgi(x)


def tekshir(x):
    a, b = mosla(DATA)
    r = [v - hisobla(t) for t, v in DATA]
    print(f"Eng kichik kvadratlar usuli. a = {a:.10g}, b = {b:.10g}")
    # Logarifmik dekrement βT bo‘lib, uni topish uchun davr ham kerak.
    print(f"So‘nish sur’ati β (1/s) = {-b:.10g}")
    print("Qoldiqlar:", [round(v, 10) for v in r])
    print(f"Qoldiqlar kvadratlari yig‘indisi = {sum(v*v for v in r):.10g}")
    print(f"Normal tenglamalar qoldiqlari = {sum(r):.3g}, {sum(belgi(t)*e for (t, _), e in zip(DATA, r)):.3g}")


if __name__ == "__main__":
    x = 3
    print(f"Vaqt, s: {x:g}")
    print(f"Logarifmik amplituda: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, s  |  Logarifmik amplituda")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
