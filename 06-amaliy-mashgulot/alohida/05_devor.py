"""5-masala. Ikki qatlamli devor.
Ishga tushirish: python 05_devor.py
"""

def statsionar(qatlamlar, T_chap, T_ong):
    """Har qatlam (qalinlik, issiqlik o‘tkazuvchanligi, bo‘laklar soni) bilan beriladi."""
    x = [0.0]                      # tugun koordinatalari (m)
    G = []                         # har bir oraliq uchun lambda/h
    for uzunlik, lam, n in qatlamlar:
        if uzunlik <= 0 or lam <= 0 or not isinstance(n, int) or n < 1:
            raise ValueError("Qatlam parametrlari musbat, bo‘laklar soni butun bo‘lsin.")
        h = uzunlik / n
        bosh = x[-1]
        for j in range(1, n + 1):
            x.append(bosh + j * h)
            G.append(lam / h)

    # a[i]*T[i-1] + b[i]*T[i] + c[i]*T[i+1] = d[i]
    N = len(G)
    if N == 0:
        raise ValueError("Kamida bitta qatlam kiriting.")
    a, b, c, d = [[0.0] * (N + 1) for _ in range(4)]
    b[0] = b[N] = 1.0
    d[0], d[N] = T_chap, T_ong
    for i in range(1, N):
        # Chapdan kelgan va o‘ngga ketgan issiqlik oqimlari teng.
        a[i] = -G[i-1]
        b[i] = G[i-1] + G[i]
        c[i] = -G[i]

    # Uch diagonalli sistemani progonka usuli bilan yechamiz.
    for i in range(1, N + 1):
        r = a[i] / b[i-1]
        b[i] -= r * c[i-1]
        d[i] -= r * d[i-1]
    T = [0.0] * (N + 1)
    T[N] = d[N] / b[N]
    for i in range(N - 1, -1, -1):
        T[i] = (d[i] - c[i] * T[i+1]) / b[i]

    # Furye qonuni. Musbat oqim chapdan o‘ngga yo‘nalgan.
    oqimlar = [G[i] * (T[i] - T[i+1]) for i in range(N)]
    return x, T, oqimlar


def devor(n1=24, n2=6, d2=0.06):
    d1, lam1 = 0.24, 0.80          # birinchi qatlam
    lam2 = 0.04                    # ikkinchi qatlam
    S, soat = 8.0, 24.0
    T_ich, T_tash = 22.0, -5.0
    qatlamlar = [(d1, lam1, n1), (d2, lam2, n2)]
    x, T, oqimlar = statsionar(qatlamlar, T_ich, T_tash)

    # n1-tugun aynan qatlamlar chegarasiga to‘g‘ri keladi.
    T_chegara = T[n1]
    q1, q2 = oqimlar[n1-1], oqimlar[n1]
    q = (q1 + q2) / 2
    P = S * q                      # W
    Q = P * soat / 1000            # kW h

    # Analitik tekshiruv uchun ikki qatlamning termik qarshiliklari qo‘shiladi.
    q_aniq = (T_ich - T_tash) / (d1/lam1 + d2/lam2)
    T_aniq = T_ich - q_aniq * d1 / lam1
    return dict(x=x, T=T, d2=d2, chegara=d1, T_chegara=T_chegara, q1=q1, q2=q2,
                q=q, P=P, Q=Q, q_aniq=q_aniq, T_aniq=T_aniq, oqimlar=oqimlar)


def devor_natijasi(r):
    print("5. Ikki qatlamli devor")
    print(f"   Tutashuvda q1 = {r['q1']:.5f} W/m^2, q2 = {r['q2']:.5f} W/m^2")
    print(f"   Tutashuv harorati = {r['T_chegara']:.4f} °C")
    print(f"   Quvvat = {r['P']:.2f} W, bir sutkada Q = {r['Q']:.3f} kW·h")
    print(f"   Analitik q = {r['q_aniq']:.4f} W/m^2, T = {r['T_aniq']:.4f} °C")
    print(f"   Oqim zichligi xatosi = {abs(r['q']-r['q_aniq']):.2e} W/m^2")


def qoplama_tahlili():
    print("   Izolyatsiya qalinligi va sutkalik energiya sarfi")
    for cm in (3, 6, 9):
        a = devor(n2=cm, d2=cm / 100)
        print(f"   {cm} cm: q = {a['q']:.3f} W/m^2, Q = {a['Q']:.4f} kW·h")


if __name__ == "__main__":
    devor_natijasi(devor())
    qoplama_tahlili()
