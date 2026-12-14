"""16-amaliy mashg‘ulot, 3-misol. Oshkor sxemada nomanfiylik va tebranish.

Kirish x — qadam raqami. Natija — diskret qiymat.
Python 3 standart kutubxonasi yetarli.
"""


def qadam(k, u):
    return u+.3*(4-6*u)


def ketma_ketlik(n, boshlangich=2):
    if int(n) != n or n < 0:
        raise ValueError("Qadam soni manfiy bo‘lmagan butun son bo‘lsin")
    u = [boshlangich]
    for k in range(int(n)):
        u.append(qadam(k, u[-1]))
    return u


def hisobla(x):
    return ketma_ketlik(x)[-1]


def tekshir(x):
    print("Ketma-ket qiymatlar:", ketma_ketlik(x))
    print("Boshlang‘ich qiymat 1% oshsa:", ketma_ketlik(x, 2*1.01)[-1])


if __name__ == "__main__":
    x = 3
    print(f"Qadam raqami: {x:g}")
    print(f"Diskret qiymat: {hisobla(x):.10g}")
    tekshir(x)
    print("\nQadam raqami  |  Diskret qiymat")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
