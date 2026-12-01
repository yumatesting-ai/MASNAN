#!/usr/bin/env python3
"""Generator episode "Kopi Kepanasan" (narator tunggal, 54,3 dtk) — lokasi warung.
Waktu kalimat dari potongan suara VO (kopi_dingin.mp3): 38 potongan cocok 1:1 dengan 37 kalimat naskah.
Jalankan: python3 episodes/src/kopi-dingin.py -> episodes/kopi-dingin.json"""
import json, os
OUT = os.path.join(os.path.dirname(__file__), "..", "kopi-dingin.json")
END = 54.28
NARR = [(0.13, 2.03, "Pak Hasan pesan kopi di warung Bu Atin."), (2.55, 3.79, "Kopinya datang."), (4.04, 5.17, "Asapnya mengepul."),
 (5.61, 6.50, "Panas sekali!"), (6.99, 8.21, "Pak Hasan meniup pelan."), (8.93, 9.25, "“Fuh.”"), (9.91, 10.82, "Masih panas."),
 (11.19, 12.61, "Pak Hasan meniup lebih kencang."), (13.13, 13.63, "“Fuuuh!”"), (14.33, 15.36, "Masih panas."),
 (15.75, 18.24, "Pak Hasan tarik napas paaanjang..."), (18.67, 19.59, "“FUUUUUH!”"), (20.02, 20.92, "Kopinya muncrat..."),
 (21.26, 22.31, "kena muka Bu Atin!"), (22.68, 23.06, "Byur!"), (23.53, 24.35, "Bu Atin diam."), (24.86, 25.60, "Mukanya cokelat."),
 (26.21, 27.44, "Kumisnya jadi dua."), (27.87, 28.65, "Pak Hasan panik."), (28.95, 29.77, "Dia ambil kipas."), (30.18, 31.06, "Kipas pelan..."),
 (31.42, 32.24, "kipas kencang..."), (32.55, 33.70, "kipas paling kencang!"), (34.00, 35.24, "Wuuush!"), (35.61, 36.59, "Kopinya aman."),
 (37.12, 38.71, "Tapi peci Pak RT terbang."), (39.09, 40.10, "Sandal Bima terbang."), (40.40, 41.55, "Si Oyen ikut terbang!"),
 (41.97, 43.74, "Akhirnya Pak Hasan duduk diam."), (44.29, 44.84, "Menunggu."), (45.38, 46.11, "Lama sekali."), (46.54, 47.76, "Sampai kopinya dingin."),
 (48.17, 49.62, "Pak Hasan senyum, lalu minum."), (50.10, 50.53, "Slurp."), (51.07, 51.69, "“Bu Atin..."), (52.04, 52.75, "kopinya dingin."),
 (53.25, 54.01, "Minta yang panas, ya.”")]
QUOTES = [("hasan", 51.07, 54.01, "Bu Atin... kopinya dingin. Minta yang panas, ya.", "happy")]
OYEN = {"color": "#e59a4c", "stripe": "#b8692c"}
HASAN, ATIN, RT, BIMA = (1.35, 7.9), (0.35, 7.9), (-2.85, 7.46), (-1.0, 6.4)   # Bu Atin berdiri di samping Pak Hasan (saling berhadapan)
KURSI = (2.2, 6.4); BANGKU_OYEN = (-0.9, 0.48, 7.36)
CUP = (1.08, 1.12, 7.88)               # gelas kopi tepat di depan mulut Pak Hasan (saat meniup)
ATIN_FACE = (0.5, 1.02, 7.87)
DIRTY = "dirty=1;coffeeMus=1"

def seq(who, start, parts, end=END):
    out = []
    for i, (t, c) in enumerate(parts):
        t1 = parts[i + 1][0] if i + 1 < len(parts) else end
        out.append(f"{c}{'@' + start if i == 0 else ''}/{round(t1 - t, 2)}")
    return f"{who}:" + "+".join(out)

C = "face=l"   # Pak Hasan menghadap Bu Atin (kiri)
CAST = ", ".join([
 seq("hasan", f"{HASAN[0]},{HASAN[1]}", [(0, "idle_side{face=l;expr=smile}"), (2.55, "idle_side{face=l;armR=45;elbowR=40;expr=happy}"), (3.3, f"coffee_hold{{{C};expr=happy}}"), (4.0, f"coffee_hold{{{C}}}"), (5.61, f"coffee_hot{{{C}}}"), (6.99, f"coffee_hold{{{C};expr=determined}}"),
   (8.4, f"blow_soft{{{C}}}"), (9.91, f"coffee_hold{{{C};expr=deadpan}}"), (11.19, f"coffee_hold{{{C};expr=determined}}"), (12.4, f"blow_hard{{{C}}}"),
   (14.33, f"coffee_hold{{{C};expr=badmood}}"), (15.75, f"inhale{{{C}}}"), (18.55, f"blow_huge{{{C}}}"), (20.0, f"coffee_hold{{{C};expr=shocked}}"),
   (23.53, f"coffee_hold{{{C};expr=nervous;sweat=1}}"), (26.21, f"coffee_hold{{{C};expr=sheepish}}"), (27.87, f"coffee_panic{{{C}}}"),
   (29.3, f"coffee_hold{{{C};holdL=fan;armL=40;elbowL=60;expr=determined}}"), (30.18, f"fan_coffee1{{{C}}}"), (31.42, f"fan_coffee2{{{C}}}"),
   (32.55, f"fan_coffee3{{{C}}}"), (35.61, f"fan_coffee3{{{C};steam=0}}"), (41.6, f"walk{{holdR=coffee;armR=-24;elbowR=138;steam=0}}@1.35,7.9>1.3,5.85>kursi_plastik"),
   (43.4, "sit_wait_coffee_side{face=l;steam=0}"), (48.17, "sit_sip_side{face=l;steam=0}"), (51.07, "sit_wait_coffee_side{face=l;steam=0;expr=smile;eyes=happy;mouth=smile}")]),
 seq("atin", f"{ATIN[0]},{ATIN[1]}", [(0, "idle_side{face=r;expr=smile}"), (2.55, "idle_side{face=r;armR=60;elbowR=20;holdR=coffee;expr=smile}"), (3.3, "idle_side{face=r;expr=smile}"),
   (15.75, "idle_side{face=r;expr=suspicious}"), (18.67, "idle_side{face=r;expr=surprised}"), (20.0, "idle_side{face=r;expr=shocked;eyes=wide}"), (22.68, f"idle{{expr=deadpan;{DIRTY}}}"),
   (34.0, f"idle{{expr=deadpan;{DIRTY};hairSway=-4}}"), (41.6, f"idle_three{{face=r;expr=deadpan;{DIRTY}}}"),
   (53.25, f"idle_three{{face=r;expr=badmood;{DIRTY};anger=1}}")]),
 seq("rt", "duduk_meja", [(0, "sit_read"), (37.12, "sit{expr=shocked;noAcc=1;hold=null}"), (38.9, "sit{expr=deadpan;noAcc=1;gloom=1}"),
   (45.38, "sit_read{expr=deadpan}")]),
 seq("bima", f"{BIMA[0]},{BIMA[1]}", [(0, "idle_three{face=r}"), (18.67, "idle_three{face=r;expr=surprised}"), (22.68, "laugh"),
   (24.0, "idle_three{face=r;expr=smile}"), (34.0, "idle_three{face=r;expr=surprised;hairSway=-4}"), (39.09, "idle{expr=shocked;barefoot=r}"),
   (40.6, "idle_three{face=r;expr=deadpan;barefoot=r}"), (45.38, "idle_three{face=r;expr=smile}"), (51.07, "idle_three{face=r;expr=deadpan}")]),
])

def F(t, txt, **k):
    d = {"type": "text", "t": t, "dur": k.pop("dur", 1.0), "text": txt, "size": k.pop("size", 0.1), "rot": k.pop("rot", -6)}; d.update(k); return d
def SH(t, amp=0.03, dur=0.35): return {"type": "shake", "t": t, "dur": dur, "amp": amp}
FX = [
 # kipas bambu tergeletak di meja jualan sampai diambil Pak Hasan
 {"type": "prop", "kind": "fan", "hold": "start", "keys": [[0, 2.3, 0.96, 8.55, 80], [29.25, 2.3, 0.96, 8.55, 80], [29.3, 2.3, 0.96, 8.55, 80, 0, "hide"]]},   # di meja kompor
 # gumpalan kopi slow-motion dari gelas ke muka Bu Atin
 {"type": "prop", "kind": "blob", "hold": "none", "keys": [[18.75, CUP[0] - 0.12, CUP[1], CUP[2], 0, 0, "hide"], [18.8, CUP[0] - 0.12, CUP[1], CUP[2], 0], [20.02, CUP[0] - 0.22, CUP[1] + 0.03, CUP[2] - 0.01, 0, 0.03],
   [22.65, ATIN_FACE[0] + 0.06, ATIN_FACE[1], ATIN_FACE[2] - 0.02, 0, 0.04], [22.7, *ATIN_FACE, 0, 0, "hide"]]},
 {"type": "splash", "t": 22.68, "x": ATIN_FACE[0], "y": ATIN_FACE[1], "z": ATIN_FACE[2] - 0.05, "n": 26, "size": 1.0, "color": "#6b3f22"},
 F(8.95, "fuh~", sx=0.62, sy=0.36, size=0.06, dur=0.7), F(13.13, "FUUUH!", sx=0.62, sy=0.34, size=0.08, dur=0.8),
 F(18.67, "FUUUUUH!!", sy=0.24, size=0.13, dur=1.2), SH(18.67, 0.04, 0.6),
 F(20.1, "SLOW MOTION...", sx=0.5, sy=0.15, size=0.05, rot=0, dur=2.4),
 F(22.68, "BYUR!", sy=0.26, size=0.14, dur=1.0), SH(22.68, 0.05, 0.5), {"type": "burst", "t": 22.68, "sx": 0.5, "sy": 0.42},
 F(26.3, "KUMIS x2!", sy=0.22, size=0.09, dur=1.4),
 F(30.2, "kipas pelan", sx=0.3, sy=0.3, size=0.05, dur=1.0), F(31.45, "kipas kencang!", sx=0.35, sy=0.28, size=0.065, dur=1.0),
 F(32.6, "PALING KENCANG!!", sy=0.24, size=0.08, dur=1.3),
 {"type": "wind", "t0": 33.9, "t1": 41.7, "dir": -1, "n": 18}, F(34.0, "WUUUSH!", sy=0.22, size=0.13, dur=1.4), SH(34.0, 0.02, 1.2),
 # yang terbang tertiup angin kipas (ke kiri): peci Pak RT, sandal Bima, Si Oyen
 {"type": "prop", "kind": "peci", "hold": "none", "keys": [[37.1, RT[0], 1.38, RT[1] - 0.02, 0, 0, "hide"], [37.15, RT[0], 1.38, RT[1] - 0.02, 0],
   [38.2, RT[0] - 0.9, 1.9, RT[1] - 0.3, -300, 0.3], [39.0, RT[0] - 2.0, 2.4, RT[1] - 0.5, -620, 0.2]]},
 {"type": "prop", "kind": "sandal", "hold": "none", "keys": [[39.05, BIMA[0] + 0.05, 0.04, BIMA[1], 0, 0, "hide"], [39.1, BIMA[0] + 0.05, 0.04, BIMA[1], 0],
   [39.8, BIMA[0] - 0.8, 1.0, BIMA[1] - 0.3, -400, 0.4], [40.4, BIMA[0] - 1.9, 1.6, BIMA[1] - 0.5, -800, 0.2]]},
 {"type": "prop", "kind": "cat", "hold": "end", **OYEN, "keys": [[0, *BANGKU_OYEN, 0, 0, "sit"], [40.4, *BANGKU_OYEN, 0, 0, "sit"],
   [41.0, BANGKU_OYEN[0] - 0.4, 1.6, BANGKU_OYEN[2] - 0.35, 0, 0.5, "leap", False], [41.5, -1.55, 2.44, 6.7, 0, 0.35, "leap", False],
   [41.55, -1.55, 2.44, 6.7, 0, 0, "sit"], [45.3, -1.55, 2.44, 6.7, 0, 0, "sit"], [45.38, -1.55, 2.44, 6.7, 0, 0, "sleep"]]},   # mendarat di tepi atap warung
 F(37.15, "PECI!", sx=0.3, sy=0.3, size=0.07, dur=0.9), F(39.1, "SANDAL!", sx=0.3, sy=0.3, size=0.07, dur=0.9), F(40.45, "MEOOONG!", sx=0.32, sy=0.28, size=0.08, dur=1.1),
 F(45.4, "1 JAM KEMUDIAN...", sy=0.2, size=0.08, rot=0, dur=2.2),
 F(50.1, "SLURP~", sx=0.62, sy=0.32, size=0.08, dur=0.9),
 F(53.3, "!!!", sx=0.5, sy=0.24, size=0.12, dur=1.0), SH(53.3, 0.02, 0.3),
]

def cam(x, y, z, f, h=0.47): return {"x": x, "y": y, "z": z, "f": f, "horizon": h}
SHOTS = [
 (0.0, cam(0.6, 1.9, 1.4, 760, 0.38), cam(0.85, 1.4, 3.6, 860)),          # crane turun ke warung: Pak Hasan memesan ke Bu Atin
 (2.5, cam(0.85, 1.25, 6.0, 1150), cam(0.85, 1.25, 6.15, 1200)),           # Bu Atin menyerahkan kopi (dua tokoh berhadapan)
 (4.0, cam(0.95, 1.02, 7.0, 1450, 0.45), cam(0.95, 1.04, 7.05, 1600, 0.45)),  # insert: asap mengepul
 (5.55, cam(1.15, 1.3, 6.5, 1450), cam(1.15, 1.3, 6.6, 1550)),             # "Panas sekali!"
 (6.95, cam(1.1, 1.28, 6.45, 1450), cam(1.1, 1.28, 6.55, 1550)),           # tiup pelan (mulut ke gelas)
 (11.15, cam(1.12, 1.3, 6.7, 1650), cam(1.12, 1.3, 6.8, 1800)),            # tiup kencang (lebih dekat)
 (15.7, cam(1.25, 0.85, 6.4, 1250, 0.66), cam(1.25, 0.85, 6.6, 1500, 0.66)),  # tarik napas: low angle push-in
 (18.6, cam(0.85, 1.25, 6.0, 1150), cam(0.85, 1.25, 6.05, 1180)),          # FUUUUH! dua tokoh berhadapan
 (20.0, cam(0.8, 1.15, 6.3, 1200), cam(0.75, 1.15, 6.45, 1350)),          # SLOW MOTION: gumpalan melayang ke muka Bu Atin
 (22.65, cam(0.45, 1.2, 7.05, 1350), cam(0.45, 1.2, 7.1, 1400)),           # BYUR! muka Bu Atin
 (23.5, cam(0.4, 1.2, 6.95, 1250), cam(0.4, 1.2, 7.1, 1350)),              # Bu Atin diam, muka cokelat
 (26.15, cam(0.85, 1.28, 6.55, 1350), cam(0.85, 1.28, 6.6, 1400)),         # dua kumis
 (27.8, cam(1.05, 1.25, 5.9, 1150), cam(1.05, 1.25, 6.05, 1200)),          # panik, ambil kipas
 (30.15, cam(1.15, 1.15, 6.1, 1250), cam(1.15, 1.15, 6.2, 1300)),          # kipas pelan
 (31.4, cam(1.15, 1.15, 6.4, 1450), cam(1.15, 1.15, 6.5, 1550)),           # kipas kencang
 (32.5, cam(1.15, 1.15, 6.7, 1700), cam(1.15, 1.15, 6.8, 1850)),           # kipas paling kencang
 (33.95, cam(-0.2, 1.4, 3.0, 800), cam(-0.2, 1.4, 3.2, 820)),              # WUUUSH! lebar: seluruh warung
 (35.55, cam(1.05, 1.02, 7.0, 1500, 0.45), cam(1.05, 1.02, 7.05, 1550, 0.45)),  # insert: kopi aman (asap hilang)
 (37.05, cam(-2.7, 1.4, 4.9, 1000), cam(-3.4, 1.8, 4.6, 900)),             # peci Pak RT terbang (pan ikut)
 (39.0, cam(-1.2, 0.95, 4.3, 950), cam(-2.0, 1.3, 4.1, 880)),              # sandal Bima terbang
 (40.35, cam(-1.0, 1.4, 4.4, 950), cam(-1.3, 2.0, 4.0, 900)),              # Oyen terbang -> mendarat di atap
 (41.9, cam(1.7, 1.25, 3.9, 1050), cam(1.9, 1.15, 4.3, 1150)),             # duduk menunggu
 (45.35, cam(0.2, 1.6, 2.4, 850), cam(0.3, 1.6, 2.7, 880)),                # 1 JAM KEMUDIAN (semua tampak, Oyen tidur di atap)
 (46.5, cam(1.85, 1.0, 4.9, 1250, 0.45), cam(1.85, 1.0, 5.0, 1350, 0.45)),  # kopi dingin (tanpa asap)
 (48.1, cam(2.15, 1.1, 4.75, 1350), cam(2.15, 1.1, 4.85, 1450)),           # senyum, minum, slurp
 (51.0, cam(1.3, 1.3, 3.0, 780), cam(1.3, 1.3, 3.2, 800)),                # "Bu Atin... minta yang panas"
 (53.2, cam(0.4, 1.2, 6.95, 1300), cam(0.4, 1.2, 7.1, 1450)),              # reaksi Bu Atin
]
CUT = lambda t, c: dict(t=round(t, 2), ease="cut", **c)
CAMKEYS = []
for i, (a, c0, c1) in enumerate(SHOTS):
    b = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else END
    CAMKEYS += [dict(t=round(a, 2), **c0), CUT(b - 0.01, c1) if i + 1 < len(SHOTS) else dict(t=round(b, 2), **c1)]

LOOKS = [
 {"t0": 0, "t1": 4.0, "who": "hasan", "at": "atin"}, {"t0": 4.0, "t1": 18.6, "who": "hasan", "at": list(CUP)},
 {"t0": 0, "t1": 20.0, "who": "atin", "at": "hasan"}, {"t0": 20.0, "t1": 22.68, "who": "atin", "at": list(CUP)},
 {"t0": 18.6, "t1": 23.5, "who": "hasan", "at": "atin"}, {"t0": 22.68, "t1": 41.6, "who": "atin", "at": "hasan"},
 {"t0": 29.3, "t1": 35.6, "who": "hasan", "at": list(CUP)}, {"t0": 0, "t1": 37.0, "who": "rt", "at": [RT[0] + 0.3, 0.9, RT[1] - 0.3]},
 {"t0": 37.1, "t1": 39.0, "who": "rt", "at": [RT[0] - 2.5, 2.8, RT[1] - 0.4]}, {"t0": 39.0, "t1": 45.3, "who": "rt", "at": "hasan"},
 {"t0": 0, "t1": 39.0, "who": "bima", "at": "hasan"}, {"t0": 39.1, "t1": 40.6, "who": "bima", "at": [BIMA[0] - 2.5, 2.0, BIMA[1] - 0.4]},
 {"t0": 40.6, "t1": END, "who": "bima", "at": "hasan"}, {"t0": 41.6, "t1": 51.0, "who": "atin", "at": "hasan"},
 {"t0": 43.4, "t1": 51.0, "who": "hasan", "at": [KURSI[0] - 0.1, 0.9, KURSI[1] - 0.3]}, {"t0": 51.0, "t1": END, "who": "hasan", "at": "atin"},
 {"t0": 51.0, "t1": END, "who": "atin", "at": "hasan"},
]

ep = {"title": "Kopi Kepanasan", "format": "portrait", "hd": True, "captionStyle": "shorts", "captionCaps": True,
      "keywords": ["KOPI", "PANAS", "FUH", "FUUUH", "FUUUUUH", "MUNCRAT", "BYUR", "COKELAT", "KUMISNYA", "KIPAS", "WUUUSH", "PECI", "SANDAL", "OYEN", "DINGIN", "SLURP"],
      "music": {"style": "kocak", "tense_until": 0, "bpm": 112},
      "sfx": [{"t": 2.6, "type": "pop"}, {"t": 8.95, "type": "whoosh"}, {"t": 13.13, "type": "whoosh"}, {"t": 18.67, "type": "whoosh"}, {"t": 22.68, "type": "thud"},
              {"t": 26.3, "type": "pop"}, {"t": 26.6, "type": "pop"}, {"t": 34.0, "type": "rustle"}, {"t": 37.15, "type": "pop"}, {"t": 39.1, "type": "pop"},
              {"t": 40.45, "type": "boing"}, {"t": 45.4, "type": "dundun"}, {"t": 50.1, "type": "pop"}, {"t": 53.3, "type": "wahwah"}],
      "scenes": [{"judul": "Warung: kopi kepanasan", "loc": "warung", "extras": "off", "locopts": {"noCat": True}, "seconds": END, "cast": CAST, "camkeys": CAMKEYS, "fx": FX,
                  "dialog": [{"who": "narator", "noname": True, "at": a, "dur": round(b - a, 2), "text": x} for a, b, x in NARR]
                          + [{"who": w, "nosub": True, "emo": e, "at": a, "dur": round(b - a, 2), "text": x} for w, a, b, x, e in QUOTES],
                  "looks": LOOKS, "visual": "", "narasi": ""}]}
json.dump(ep, open(OUT, "w"), indent=1, ensure_ascii=False)
print("ok", OUT)
