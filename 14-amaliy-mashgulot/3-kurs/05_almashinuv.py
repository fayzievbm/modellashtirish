"""14-amaliy mashg‘ulot, 5-misol. Yangilanishli sistemada ichki muvozanat.

Kirish x — yangilanish sur’ati. Natija — spektral abssissa.
Python 3 standart kutubxonasi yetarli.
"""


def matritsa(x):
    return -x-.6*(x/(.2+x)-x/.6),-(.2+x),.6*(x/(.2+x)-x/.6),0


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
    x = 0.08
    print(f"Yangilanish sur’ati: {x:g}")
    print(f"Spektral abssissa: {hisobla(x):.10g}")
    tekshir(x)
    print("\nYangilanish sur’ati  |  Spektral abssissa")
    for qiymat in [0.02, 0.04, 0.06, 0.08, 0.1, 0.12, 0.14]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")
