# %% A. Runge–Kutta usuli va birinchi o‘tish
from math import sin, cos, radians, pi, sqrt, acos, log

def qadam(f, y, h):
    def sur(k, s):
        return tuple(a + s*b for a, b in zip(y, k))
    k1 = f(y)
    k2 = f(sur(k1, h/2))
    k3 = f(sur(k2, h/2))
    k4 = f(sur(k3, h))
    return tuple(u + h*(a + 2*b + 2*c + d)/6
                 for u, a, b, c, d in zip(y, k1, k2, k3, k4))

def otish(f, y, h, maqsad):
    for i in range(10000):
        z = qadam(f, y, h)
        if (y[0]-maqsad) * (z[0]-maqsad) <= 0:
            a, b = 0, h
            for _ in range(40):
                s = (a+b)/2
                u = qadam(f, y, s)
                if (y[0]-maqsad) * (u[0]-maqsad) <= 0:
                    b = s
                else:
                    a = s
            s = (a+b)/2
            return i*h + s, qadam(f, y, s)
        y = z
    raise ValueError("Berilgan holatga yetilmadi.")


# %% B. Prujinali yuk
def prujina(y):
    x, v = y
    return v, -400*x

for h in (0.01, 0.005, 0.0025, 0.001):
    t, (x, v) = otish(prujina, (0.1, 0), h, 0.06)
    xato = abs(t - acos(0.6)/20)
    print(f"h = {h:g} s, vaqt xatosi = {xato:.3e} s")

Ek, Ep = 0.25*v**2, 100*x**2
print(f"t = {t:.8f} s, v = {v:.4f} m/s")
print(f"Ek = {Ek:.3f} J, Ep = {Ep:.3f} J")


# %% C. Mayatnikning tezligi
L, g = 1.20, 9.81

def mayatnik(y):
    burchak, w = y
    return w, -(g/L)*sin(burchak)

y0 = (radians(60), 0)
for burchak in (30, 0):
    t, (u, w) = otish(mayatnik, y0, 0.005, radians(burchak))
    v = L*abs(w)
    E = 0.25*v**2 + 0.5*g*L*(1-cos(u))
    print(f"{burchak} gradus: t = {t:.6f} s")
    print(f"Tezlik = {v:.6f} m/s, E = {E:.4f} J")


# %% D. Tebranish davri
T0 = 2*pi*sqrt(L/g)
for burchak in (5, 30, 60, 90):
    y0 = (radians(burchak), 0)
    t, holat = otish(mayatnik, y0, 0.005, 0)
    davr = 4*t
    farq = 100*(davr-T0)/davr
    print(f"{burchak} gradus: {davr:.5f} s, {farq:.3f}%")


# %% E. Suvning isishi va energiya balansi
def isish(H):
    def f(y):
        T, Q = y
        P = H*(T-20)
        return (700-P)/6300, P
    return f

t, (T, Q) = otish(isish(10), (20, 0), 5, 70)
dU = 6300*(T-20)
print(f"Vaqt = {t:.6f} s, xato = {abs(t-630*log(3.5)):.2e} s")
print(f"Suv = {dU/1000:.3f} kJ, xona = {Q/1000:.3f} kJ")
print(f"Balans qoldig‘i = {abs(700*t-dU-Q):.2e} J")


# %% F. Haroratdan H ni baholash
def bahola(kuzatuv):
    a, b = 0.0, 30.0
    for _ in range(36):
        H = (a+b)/2
        f = isish(H)
        y = (20, 0)
        for _ in range(120):
            y = qadam(f, y, 5)
        if y[0] > kuzatuv:
            a = H
        else:
            b = H
    return (a+b)/2

for T in (62.89, 62.99, 63.09):
    print(f"T = {T:.2f} °C, H = {bahola(T):.5f} W/K")


# %% G. Haroratni progonka usuli bilan hisoblash
def harorat(G, chap, ong):
    n = len(G)
    a, b, c, d = [[0.0]*(n+1) for _ in range(4)]
    b[0] = b[n] = 1
    d[0], d[n] = chap, ong
    for i in range(1, n):
        a[i] = -G[i-1]
        b[i] = G[i-1] + G[i]
        c[i] = -G[i]
    for i in range(1, n+1):
        r = a[i]/b[i-1]
        b[i] -= r*c[i-1]
        d[i] -= r*d[i-1]
    T = [0.0]*(n+1)
    T[n] = d[n]/b[n]
    for i in range(n-1, -1, -1):
        T[i] = (d[i]-c[i]*T[i+1])/b[i]
    q = [G[i]*(T[i]-T[i+1]) for i in range(n)]
    return T, q


# %% H. Bir jinsli sterjen
G = [200/0.01]*50
T, q = harorat(G, 90, 30)
P = q[0]*0.0004
Q = P*600
print(f"T = {T[20]:.2f} °C, q = {q[0]:.2f} W/m^2")
print(f"P = {P:.2f} W, Q = {Q:.2f} J")
print(f"Oqim zichliklari farqi = {max(q)-min(q):.2e} W/m^2")
for i in range(0, 51, 10):
    print(f"{i} cm: {T[i]:.2f} °C")


# %% I. Ikki qatlamli devor
for cm in (3, 6, 9):
    G = [0.8/0.01]*24 + [0.04/0.01]*cm
    T, q = harorat(G, 22, -5)
    P = 8*q[23]
    Q = P*24/1000
    print(f"{cm} cm: q = {q[23]:.3f} W/m^2")
    print(f"P = {P:.2f} W, Q = {Q:.3f} kW·h")
    print(f"Tutashuv harorati = {T[24]:.2f} °C")
    assert abs(q[23]-q[24]) < 1e-8
