"""1-masala. Prujinaga biriktirilgan yuk.
Ishga tushirish: python 01_prujina.py
"""

import math


def rk4(f, y, h):
    """y' = f(y) sistemasi uchun to‘rtinchi tartibli Runge–Kutta qadami."""
    def siljit(k, qadam):
        return tuple(yi + qadam * ki for yi, ki in zip(y, k))

    k1 = f(y)
    k2 = f(siljit(k1, h / 2))
    k3 = f(siljit(k2, h / 2))
    k4 = f(siljit(k3, h))
    return tuple(yi + h * (a + 2*b + 2*c + d) / 6
                 for yi, a, b, c, d in zip(y, k1, k2, k3, k4))


def yech(f, y0, dt, oxiri):
    """Boshlang‘ich qiymatdan boshlab (vaqt, holat) juftliklarini tuzadi."""
    if dt <= 0 or oxiri <= 0:
        raise ValueError("Vaqt qadami va yakuniy vaqt musbat bo‘lsin.")
    jadval = [(0.0, y0)]
    for i in range(1, math.ceil(oxiri / dt) + 1):
        t, y = jadval[-1]
        t1 = min(i * dt, oxiri)
        jadval.append((t1, rk4(f, y, t1 - t)))
    return jadval


def birinchi_otish(f, jadval, maqsad):
    """Birinchi o‘zgaruvchi maqsadga yetgan vaqtni oraliqni teng ikkiga bo‘lib topadi."""
    t0, y0 = jadval[0]
    if y0[0] == maqsad:
        return t0, y0
    for t1, y1 in jadval[1:]:
        if y1[0] == maqsad:
            return t1, y1
        if (y0[0] - maqsad) * (y1[0] - maqsad) < 0:
            # O‘tish shu qadam ichida. Har safar qadam boshidan hisoblaymiz.
            chap, ong = 0.0, t1 - t0
            for _ in range(40):
                h = (chap + ong) / 2
                y = rk4(f, y0, h)
                if (y0[0] - maqsad) * (y[0] - maqsad) <= 0:
                    ong = h
                else:
                    chap = h
            h = (chap + ong) / 2
            return t0 + h, rk4(f, y0, h)
        t0, y0 = t1, y1
    raise ValueError("O‘tish topilmadi. Vaqt oralig‘ini yoki qadamni tekshiring.")


def prujina(dt=0.001):
    m, k = 0.50, 200.0             # kg, N/m
    A, x_nishon = 0.10, 0.06       # m

    def f(y):
        x, v = y
        return v, -k * x / m       # x' = v, v' = -kx/m

    jadval = yech(f, (A, 0.0), dt, 0.32)
    t, (x, v) = birinchi_otish(f, jadval, x_nishon)
    Ek = m * v**2 / 2
    Ep = k * x**2 / 2

    # Tekshiruv. Birinchi o‘tishda yuk chapga harakat qiladi.
    omega = math.sqrt(k / m)
    v_aniq = -omega * math.sqrt(A**2 - x_nishon**2)
    t_aniq = math.acos(x_nishon / A) / omega
    return dict(t=t, x=x, v=v, Ek=Ek, Ep=Ep, t_aniq=t_aniq, v_aniq=v_aniq,
                jadval=jadval)


def prujina_natijasi(r):
    print("1. Prujinaga biriktirilgan yuk")
    print(f"   x = {r['x']:.3f} m ga birinchi kelish vaqti = {r['t']:.8f} s")
    print(f"   v = {r['v']:.6f} m/s (chapga), tezlik moduli = {abs(r['v']):.4f} m/s")
    print(f"   Ek = {r['Ek']:.4f} J, Ep = {r['Ep']:.4f} J, E = {r['Ek']+r['Ep']:.4f} J")
    print(f"   Analitik v = {r['v_aniq']:.6f} m/s, xato = {abs(r['v']-r['v_aniq']):.2e} m/s")


if __name__ == "__main__":
    prujina_natijasi(prujina())
