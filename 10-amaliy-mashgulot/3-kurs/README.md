# 10-amaliy mashg‘ulot. Izolyatsiyalangan populyatsiyalar soni dinamikasi

Maltus, Ferxyulst–Pirl va umumlashgan Ferxyulst–Pirl modellarida o‘sish sur’ati va muhit sig‘imini taqqoslash.

Har bir fayl alohida ishlaydi. Python 3 standart kutubxonasi yetarli. Kerakli dasturni yuklab, IDLE muharririda F5 ni bosing yoki terminalda quyidagi buyruqni bajaring.

```bash
python 01_maltus.py
```

Birinchi natija yechilgan misolga tegishli. So‘ng grafik uchun yetti nuqta hisoblanadi. Yangi qiymatni sinash uchun `hisobla(x)` funksiyasiga beriladigan sonni almashtiring.

## 1. [Maltus modelini kuzatuvlarga moslash](01_maltus.py)

Ketma-ket besh yil boshida sonning natural logarifmlari 4,60, 4,73, 4,78, 4,94 va 5,01. Maltus koeffitsiyentini baholang. Uchinchi yil oxiridagi logarifmni toping.

**Kirish** — vaqt, yil. **Natija** — sonning logarifmi.

Namuna uchun `x = 3`. Hisob natijasi **4,915**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 2. [Ferxyulst–Pirl modeli va burilish nuqtasi](02_logistika.py)

Dastlab 100 bosh, muhit sig‘imi 500 bosh. Kichik zichlikdagi o‘sish koeffitsiyenti yiliga 0,4. Uch yillik prognozni toping.

**Kirish** — vaqt, yil. **Natija** — kutiladigan son.

Namuna uchun `x = 3`. Hisob natijasi **226,7803**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 3. [Umumlashgan modelda daraja ta’siri](03_umumlashgan.py)

Oldingi misoldagi son va sig‘im saqlansin. Zichlik nisbati endi ikkinchi darajada qatnashadi. Uch yillik prognozni hisoblang.

**Kirish** — vaqt, yil. **Natija** — kutiladigan son.

Namuna uchun `x = 3`. Hisob natijasi **280,5082**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 4. [Uch kuzatuvdan muhit sig‘imini tiklash](04_sigim.py)

Teng vaqt oraliqlarida 100, 150, 210 bosh kuzatildi. Logistik o‘sish farazida muhit sig‘imini aniqlang.

**Kirish** — oxirgi kuzatuv. **Natija** — sig‘im.

Namuna uchun `x = 210`. Hisob natijasi **450**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.

## 5. [Diskret logistikada barqarorlik yo‘qolishi](05_diskret.py)

Sig‘im 500, dastlabki son 100. Yillik yangilanish koeffitsiyenti 1,8. Oltinchi qadamdagi sonni baholang.

**Kirish** — yil tartibi. **Natija** — kutiladigan son.

Namuna uchun `x = 6`. Hisob natijasi **488,3137**.

Tekshiruv natijalarini Word faylidagi hisoblar bilan taqqoslang.
