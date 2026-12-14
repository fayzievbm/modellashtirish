"""1-amaliy mashg‘ulot, 1-misol. Ombor sarfini kuzatuvlardan baholash.

Kirish x — vaqt, kun. Natija — zaxira, kg.
Python 3 standart kutubxonasi yetarli.
"""


DATA = [(0,361),(1,332),(2,297),(3,275),(4,233)]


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
    print("a va b:", mosla(DATA))
    r = [v-hisobla(t) for t, v in DATA]
    print("Qoldiqlar:", r)
    print("Qoldiqlar kvadratlari yig‘indisi:", sum(i*i for i in r))


if __name__ == "__main__":
    x = 3
    print(f"Vaqt, kun: {x:g}")
    print(f"Zaxira, kg: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, kun  |  Zaxira, kg")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
