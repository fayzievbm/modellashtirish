"""12-amaliy mashg‘ulot, 2-misol. Cheklangan o‘lja va barqarorlik.

Kirish x — muhit sig‘imi. Natija — spektral abssissa.
Python 3 standart kutubxonasi yetarli.
"""


def matritsa(x):
    return -1/x,-1,1-1/x,0


def spektr(x):
    a, b, c, d = matritsa(x)
    iz, det = a+d, a*d-b*c
    ildiz = complex(iz*iz-4*det)**0.5
    return (iz + ildiz)/2, (iz - ildiz)/2


def hisobla(x):
    return max(z.real for z in spektr(x))


def tekshir(x):
    a, b, c, d = matritsa(x)
    z, w = spektr(x)
    print("Xos qiymatlar:", z, w)
    print("Iz va determinant bo‘yicha xatolar:", abs(z+w-a-d), abs(z*w-a*d+b*c))


if __name__ == "__main__":
    x = 3
    print(f"Muhit sig‘imi: {x:g}")
    print(f"Spektral abssissa: {hisobla(x):.10g}")
    tekshir(x)
    print("\nMuhit sig‘imi  |  Spektral abssissa")
    for qiymat in [1.5, 2, 2.5, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
