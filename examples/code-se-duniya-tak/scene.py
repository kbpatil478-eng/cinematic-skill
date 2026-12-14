"""Code Se Duniya Tak: 60 second Hindi documentary, night look.

One board, snake layout: four rows, camera travels hero to hero,
then pulls back to the whole board under the title.
"""
from engine import BigText, Card, Film, PenMark, Print, Route, Stamp

GOLD = (240, 180, 80)
CREAM = (245, 238, 220)
TEAL = (64, 180, 190)
RED = (200, 60, 50)
CARD_W, CARD_H = 3400, 1900

# hero positions, snake order
POS = {
    1: (-9200, -4300), 2: (-3100, -4300), 3: (3100, -4300), 4: (9200, -4300),
    5: (9200, -4300), 6: (3100, -1450), 7: (-3100, -1450), 8: (-9200, -1450),
    9: (-9200, 1450), 10: (-3100, 1450), 11: (3100, 1450), 12: (9200, 1450),
    13: (9200, 4300), 14: (3100, 4300), 15: (-3100, 4300), 16: (-9200, 4300),
}

CARDS = {
    3: ("LIKHO", ["Galti hoti hai", "Phir dobara koshish"]),
    4: ("EK COMPUTER", ["Code band tha", "Sirf ek machine mein"]),
    6: ("SHURU SE", ["Wahi kaam", "Phir se, har baar"]),
    8: ("GITHUB", ["Code rakhne se zyada", "Logon ko jodne ki jagah"]),
    9: ("CHAUPAAL", ["Duniya bhar ke log", "Ek hi jagah"]),
    10: ("HAR BADLAAV", ["Kisne, kab, kyun", "Sab darj hai"]),
    11: ("MILKAR", ["Student ki shuruaat", "Anjaan ki madad"]),
    13: ("KHULA CODE", ["Padho", "Istemaal karo, behtar banao"]),
    15: ("YAAD RAKHNA", ["Har app ke peeche", "Kisi ki mehnat hai"]),
}


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night")

    # routes between heroes draw on as each new line starts
    order = [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
    for a, b in zip(order, order[1:]):
        film.add(Route(POS[a], POS[b], t_in=L(b) - 0.25, dur=0.6, bend=-0.08, width=14, rgb=(40, 120, 130)))

    # 1 poster print, 2 the question
    film.add(Print("P01", *POS[1], 2300, rot=-1.5, t_in=L(1) - 0.1, pin=False,
                   label="EK AKELA CODER", label_t=W(1, "अकेला")))
    film.add(BigText("EK LINE OF CODE?", *POS[2], 620, L(2) - 0.1, rgb=GOLD, type_on=0.8))
    film.add(PenMark("underline", POS[2][0], POS[2][1] + 420, 4600, 60,
                     t_in=W(2, "दुनिया") - 0.2, dur=0.5, width=34, rgb=TEAL))

    # cards
    for line, (title, lines) in CARDS.items():
        x, y = POS[line]
        film.add(Card(x, y, CARD_W, CARD_H, L(line) + 0.05, title=title, lines=lines,
                      accent=GOLD, title_size=320, body_size=155))

    # 5 stamp slams on the word gayab
    film.add(Stamp("GAYAB", POS[4][0], POS[4][1] + 250, size=420, rot=-9,
                   t_in=W(5, "गायब") - 0.1, rgb=RED))

    # 7 the year rolls up
    film.add(BigText("2008", *POS[7], 950, L(7) + 0.1, rgb=GOLD, type_on=0.9, hit=0.5))
    film.add(BigText("GITHUB AAYA", POS[7][0], POS[7][1] + 620, 270, W(7, "गिटहब") - 0.1, rgb=CREAM))

    # 12 and 14 big type moments
    film.add(BigText("OPEN SOURCE", *POS[12], 700, L(12) + 0.1, rgb=CREAM, hit=0.7))
    film.add(BigText("BAANTNE SE", POS[14][0], POS[14][1] - 380, 640, L(14) + 0.1, rgb=CREAM))
    film.add(BigText("BADHTA HAI", POS[14][0], POS[14][1] + 380, 640, W(14, "ज्ञान", nth=1) - 0.1, rgb=GOLD, hit=0.6))

    # 16 title in the last cell
    film.add(BigText("CODE SE", POS[16][0], POS[16][1] - 560, 660, L(16) + 0.1, rgb=CREAM, type_on=0.6))
    film.add(BigText("DUNIYA TAK", POS[16][0], POS[16][1] + 120, 660, W(16, "दुनिया") - 0.15, rgb=GOLD, type_on=0.6))
    film.add(PenMark("underline", POS[16][0], POS[16][1] + 620, 4200, 60,
                     t_in=W(16, "शुरू") - 0.2, dur=0.5, width=34, rgb=TEAL))

    # sound: riser into GitHub, boom on the title, quiet room bed
    film.cue("riser", L(7) - 1.3, 0.5, dur=1.2)
    film.cue("boom", L(16) + 0.1, 0.55)
    film.room_tone = [[0, film.duration]]

    # camera: hero to hero, then the whole board
    zooms = {1: 0.5, 2: 0.52, 5: 0.66, 7: 0.6, 12: 0.55, 14: 0.52, 16: 0.55}
    film.shot(0.0, *POS[1], 0.42, rot=-1.0)
    for line in range(1, 17):
        x, y = POS[line]
        z = zooms.get(line, 0.62)
        film.shot(L(line) + 0.45, x, y + 120, z, rot=-0.5 if line % 2 else 0.5)
        film.shot(E(line) - 0.1, x + 260, y + 260, z * 0.94)
    film.shot(E(16) + 0.4, 0, 0, 0.16, radius=22000, strength=0.12)
    film.shot(film.duration, 0, -300, 0.135, radius=24000, strength=0.1)
    return film
