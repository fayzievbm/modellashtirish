"""2-amaliy mashg‘ulot, 1-misol. To‘lqin kechikishini regressiya bilan ifodalash.

Kirish x — masofa, m. Natija — kechikish, s.
Python 3 standart kutubxonasi yetarli.
"""


DATA = [(0,.3),(5,1.2),(10,2.4),(20,4.1),(30,6.5)]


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
    x = 15
    print(f"Masofa, m: {x:g}")
    print(f"Kechikish, s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nMasofa, m  |  Kechikish, s")
    for qiymat in [0, 5, 10, 15, 20, 25, 30]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
