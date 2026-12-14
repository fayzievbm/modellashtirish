"""3-masala. Suvning 70 °C gacha isishi.
Ishga tushirish: python 03_suv.py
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


def isish_modeli(H, m=1.50, c=4200.0, P=700.0, xona=20.0):
    """H (W/K) berilganda harorat va yo‘qotilgan energiya o‘zgarish tezliklari."""
    def f(y):
        T, Q = y                   # suv harorati va xonaga berilgan jami issiqlik
        yoqotish = H * (T - xona)  # joriy issiqlik yo‘qotish quvvati (W)
        return (P - yoqotish) / (m * c), yoqotish
    return f


def suv(dt=5.0):
    m, c = 1.50, 4200.0            # kg, J/(kg K)
    P, H = 700.0, 10.0             # W, W/K
    T0, xona, maqsad = 20.0, 20.0, 70.0
    T_limit = xona + P / H
    if not T0 <= maqsad < T_limit:
        raise ValueError("Isish jarayonida bu haroratga chekli vaqtda erishib bo‘lmaydi.")

    f = isish_modeli(H, m, c, P, xona)
    jadval = yech(f, (T0, 0.0), dt, 1800.0)
    t, (T, Q) = birinchi_otish(f, jadval, maqsad)
    kirim = P * t
    dU = m * c * (T - T0)
    t_aniq = m * c / H * math.log((T_limit - T0) / (T_limit - maqsad))
    return dict(t=t, T=T, Q=Q, kirim=kirim, dU=dU, t_aniq=t_aniq, jadval=jadval)


def suv_natijasi(r):
    print("3. Suvning isishi")
    daqiqa, sekund = divmod(r["t"], 60)
    print(f"   T = {r['T']:.1f} °C ga yetish vaqti = {r['t']:.6f} s "
          f"({int(daqiqa)} min {sekund:.2f} s)")
    print(f"   Isitgich energiyasi = {r['kirim']/1000:.3f} kJ")
    print(f"   Suvda saqlangan energiya ortishi = {r['dU']/1000:.3f} kJ")
    print(f"   Xonaga berilgan issiqlik = {r['Q']/1000:.3f} kJ")
    print(f"   Analitik vaqt = {r['t_aniq']:.6f} s, xato = {abs(r['t']-r['t_aniq']):.2e} s")


def H_ni_top(kuzatuv=62.99, vaqt=600.0, dt=5.0):
    """3-misoldagi shartli kuzatuvdan H ni ikkiga bo‘lish usuli bilan baholaydi."""
    def farq(H):
        jadval = yech(isish_modeli(H), (20.0, 0.0), dt, vaqt)
        T, Q = jadval[-1][1]
        return T - kuzatuv

    chap, ong = 0.0, 30.0
    if farq(chap) < 0 or farq(ong) > 0:
        raise ValueError("Kuzatuvga mos H qiymati [0, 30] oralig‘ida yo‘q.")
    for _ in range(36):
        orta = (chap + ong) / 2
        if farq(orta) > 0:         # suv juda issiq, yo‘qotishni oshiramiz
            chap = orta
        else:
            ong = orta
    return (chap + ong) / 2


if __name__ == "__main__":
    suv_natijasi(suv())
    print(f"   Shartli kuzatuvdan (600 s, 62.99 °C) H = {H_ni_top():.5f} W/K")
