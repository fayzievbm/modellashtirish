"""16-amaliy mashg‘ulot, 5-misol. To‘r chastotalari va barqarorlik chegarasi.

Kirish x — diffuziya koeffitsiyenti. Natija — spektral abssissa.
Python 3 standart kutubxonasi yetarli.
"""


def matritsa(x):
    return -2*x,x,x,-2*x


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
    x = 4
    print(f"Diffuziya koeffitsiyenti: {x:g}")
    print(f"Spektral abssissa: {hisobla(x):.10g}")
    tekshir(x)
    print("\nDiffuziya koeffitsiyenti  |  Spektral abssissa")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
