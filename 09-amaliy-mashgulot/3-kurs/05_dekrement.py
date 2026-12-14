"""9-amaliy mashg‘ulot, 5-misol. Kuzatuvlardan so‘nish dekrementi.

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
    print("a va b:", mosla(DATA))
    r = [v-hisobla(t) for t, v in DATA]
    print("Qoldiqlar:", r)
    print("Qoldiqlar kvadratlari yig‘indisi:", sum(i*i for i in r))


if __name__ == "__main__":
    x = 3
    print(f"Vaqt, s: {x:g}")
    print(f"Logarifmik amplituda: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, s  |  Logarifmik amplituda")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
