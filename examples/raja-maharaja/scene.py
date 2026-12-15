"""Raja Maharaja: 60 second Hindi documentary, night look.

One board, snake layout: four rows, camera travels hero to hero,
then pulls back to the whole board under the title. No photos:
every ruler is a card or big type, nothing that looks like evidence.
"""
from engine import BigText, Card, Film, PenMark, Route, Stamp

GOLD = (240, 180, 80)
CREAM = (245, 238, 220)
TEAL = (64, 180, 190)
RED = (200, 60, 50)
CARD_W, CARD_H = 3400, 1900

# hero positions, snake order
POS = {
    1: (-9200, -4300), 2: (-3100, -4300), 3: (3100, -4300), 4: (9200, -4300),
    5: (9200, -1450), 6: (3100, -1450), 7: (-3100, -1450), 8: (-9200, -1450),
    9: (-9200, 1450), 10: (-3100, 1450), 11: (3100, 1450), 12: (9200, 1450),
    13: (9200, 4300), 14: (9200, 4300), 15: (-3100, 4300), 16: (-9200, 4300),
}

CARDS = {
    3: ("ASHOKA", ["Kalinga yuddh jeeta", "Jeet ne unhe badal diya"]),
    4: ("SHANTI KA RAASTA", ["Hinsa chhodi", "Daya ka raasta chuna"]),
    5: ("PATHAR KE STAMBH", ["Unke sandesh", "Aaj bhi khade hain"]),
    6: ("AKBAR", ["Mughal samraat", "Sadiyon baad aaye"]),
    7: ("SABKO JAGAH", ["Alag dharm, alag samudaay", "Darbaar mein jagah mili"]),
    8: ("KALA AUR VYAPAAR", ["Imaaratein bani", "Vyapaar phoola phala"]),
    9: ("SHIVAJI MAHARAJ", ["Pahadon se shuruaat", "Swarajya ki neev rakhi"]),
    10: ("KILE AUR TEZ CHAAL", ["Chhoti sena", "Kilon ki gehri samajh"]),
    11: ("LOGON KA HIT", ["Kisanon ka hit", "Aam logon ka hit"]),
    12: ("RANI LAKSHMIBAI", ["Jhansi ki Rani", "Veerta ki pehchaan"]),
}


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night")

    # routes between heroes draw on as each new line starts
    order = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16]
    for a, b in zip(order, order[1:]):
        film.add(Route(POS[a], POS[b], t_in=L(b) - 0.25, dur=0.6, bend=-0.08, width=14, rgb=(40, 120, 130)))

    # 1 the throne, 2 the identity
    film.add(BigText("EK TAKHT", POS[1][0], POS[1][1] - 420, 760, L(1) - 0.1, rgb=GOLD, type_on=0.7))
    film.add(BigText("EK TALWAAR", POS[1][0], POS[1][1] + 420, 760, W(1, "तलवार") - 0.1, rgb=CREAM, type_on=0.7))
    film.add(BigText("APNE SAMAY KI", POS[2][0], POS[2][1] - 380, 620, L(2) - 0.1, rgb=CREAM, type_on=0.8))
    film.add(BigText("PEHCHAAN", POS[2][0], POS[2][1] + 380, 760, W(2, "पहचान") - 0.15, rgb=GOLD, type_on=0.6))
    film.add(PenMark("underline", POS[2][0], POS[2][1] + 860, 4600, 60,
                     t_in=W(2, "पहचान") + 0.2, dur=0.5, width=34, rgb=TEAL))

    # cards
    for line, (title, lines) in CARDS.items():
        x, y = POS[line]
        film.add(Card(x, y, CARD_W, CARD_H, L(line) + 0.05, title=title, lines=lines,
                      accent=GOLD, title_size=300, body_size=155))

    # 13 the year, 14 the stamp over it
    film.add(BigText("1857", *POS[13], 950, L(13) + 0.1, rgb=GOLD, type_on=0.9, hit=0.5))
    film.add(BigText("HAAR NAHI MAANI", POS[13][0], POS[13][1] + 620, 270, W(13, "हार") - 0.1, rgb=CREAM))
    film.add(Stamp("AAKHRI SAANS TAK", POS[14][0], POS[14][1] + 250, size=380, rot=-9,
                   t_in=W(14, "आख़िरी") - 0.1, rgb=RED))

    # 15 the story remains
    film.add(BigText("KAHAANI", POS[15][0], POS[15][1] - 380, 700, W(15, "कहानी") - 0.3, rgb=CREAM))
    film.add(BigText("REH GAYI", POS[15][0], POS[15][1] + 380, 700, W(15, "रह") - 0.1, rgb=GOLD, hit=0.6))

    # 16 title in the last cell
    film.add(BigText("RAJA", POS[16][0], POS[16][1] - 560, 760, L(16) + 0.1, rgb=CREAM, type_on=0.6))
    film.add(BigText("MAHARAJA", POS[16][0], POS[16][1] + 120, 760, W(16, "महाराजा") - 0.15, rgb=GOLD, type_on=0.6))
    film.add(BigText("SEEKH AAJ BHI ZINDA HAI", POS[16][0], POS[16][1] + 700, 240, W(16, "सीख") - 0.1, rgb=TEAL))
    film.add(PenMark("underline", POS[16][0], POS[16][1] + 960, 4200, 60,
                     t_in=W(16, "ज़िंदा") - 0.2, dur=0.5, width=34, rgb=TEAL))

    # sound: riser into Shivaji, boom on the title, quiet room bed
    film.cue("riser", L(9) - 1.3, 0.5, dur=1.2)
    film.cue("boom", L(16) + 0.1, 0.55)
    film.room_tone = [[0, film.duration]]

    # camera: hero to hero, then the whole board
    zooms = {1: 0.5, 2: 0.52, 13: 0.6, 14: 0.66, 15: 0.52, 16: 0.55}
    film.shot(0.0, *POS[1], 0.42, rot=-1.0)
    for line in range(1, 17):
        x, y = POS[line]
        z = zooms.get(line, 0.62)
        film.shot(L(line) + 0.45, x, y + 120, z, rot=-0.5 if line % 2 else 0.5)
        film.shot(E(line) - 0.1, x + 260, y + 260, z * 0.94)
    film.shot(E(16) + 0.4, 0, 0, 0.16, radius=22000, strength=0.12)
    film.shot(film.duration, 0, -300, 0.135, radius=24000, strength=0.1)
    return film
