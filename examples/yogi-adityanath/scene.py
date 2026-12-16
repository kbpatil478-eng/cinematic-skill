"""Bharat Ki Darawni Jagahen: 3 minute Hindi horror documentary, night look.

One board, snake layout 6 x 8, camera travels hero to hero, then pulls
back to the whole board. Four AI-generated horror illustrations are
pinned as prints (labelled in credits as illustrations, not real
photos of the places). Blood red and moonlight on a near-black board,
deep booms, risers and heartbeat cues under the narration.
"""
from engine import BigText, Card, Film, PenMark, Print, Route, Stamp

RED = (240, 130, 30)
MOON = (215, 225, 235)
CREAM = (240, 232, 215)
TEAL = (70, 150, 160)
CARD_W, CARD_H = 3400, 1900

# snake layout: 6 columns, 8 rows
POS = {}
for i in range(48):
    row, col = divmod(i, 6)
    if row % 2:
        col = 5 - col
    POS[i + 1] = (-15250 + col * 6100, -10150 + row * 2900)

PHOTOS = {7: ("P01", "GARHWAL GAANV"), 17: ("P02", "GORAKHNATH MATH"),
          27: ("P03", "SANSAD"), 35: ("P04", "UTTAR PRADESH")}

CARDS = {
    2: ("EK LADKA", ["Pahad se nikla", "Ek aam ladka"]),
    4: ("SANSAD TAK", ["Sadhu se sansad", "Lamba safar"]),
    5: ("MUKHYAMANTRI", ["Bade rajya ki", "Sabse badi kursi"]),
    8: ("AJAY BISHT", ["Janm ka naam", "Ajay Mohan Singh Bisht"]),
    9: ("GARHWAL", ["Pahadon mein janm", "Aaj ka Uttarakhand"]),
    10: ("FOREST RANGER", ["Pita forest ranger", "Jangal ke paas bachpan"]),
    12: ("SAAT BHAI BEHEN", ["Bada parivaar", "Pahadi gaanv"]),
    14: ("1990", ["Mahant Avaidyanath se", "Pehli mulaqaat"]),
    15: ("GORAKHNATH MATH", ["Gorakhpur ka math", "Nath sampraday"]),
    18: ("GHAR CHHODA", ["Maa baap ko laga", "Kaam dhoondhne gaya"]),
    21: ("NATH SAMPRADAY", ["Diksha ke baad", "Yogi bane"]),
    22: ("UTTARADHIKARI", ["Guru ne chuna", "Apna uttaradhikari"]),
    24: ("RAAJNEETI", ["Math ke baad", "Raajneeti ka raasta"]),
    25: ("1998", ["Pehli baar sansad", "Gorakhpur se"]),
    28: ("2002", ["Hindu Yuva Vahini", "Banayi gayi"]),
    29: ("TEZ BAYAAN", ["Tez bolne wale", "Neta ki pehchaan"]),
    31: ("AALOCHAK", ["Bayaanon par", "Sawaal uthte rahe"]),
    32: ("SEPT 2014", ["Guru ka nidhan", "Math ki zimmedari"]),
    33: ("MAHANT", ["Gorakhnath Math ke", "Mahant bane"]),
    36: ("2017 CHUNAAV", ["Uttar Pradesh", "Chunaav ka saal"]),
    38: ("KANOON VYAVASTHA", ["Samarthak kehte hain", "Vyavastha majboot hui"]),
    39: ("VIKAAS", ["Vikaas aur nivesh", "Sarkar ki baat"]),
    40: ("CHINTA", ["Aalochak jatate hain", "Neetiyon par chinta"]),
    41: ("2022", ["Phir chunaav jeete", "Dusri term mili"]),
    44: ("MATH SE SATTA", ["Math se satta tak", "Lamba safar"]),
    45: ("RAAY ALAG", ["Har kisi ki raay", "Alag alag hai"]),
}

BIG = {
    1: ("PAHADI", "GAANV", RED),
    3: ("PEHLE", "SADHU", MOON),
    6: ("YOGI", "ADITYANATH", RED),
    13: ("GANIT MEIN", "BSc", RED),
    16: ("DISHA", "BADAL GAYI", MOON),
    19: ("15 FEB 1994", "DIKSHA", RED),
    20: ("AJAY SE", "YOGI", RED),
    23: ("MATH KI", "ZIMMEDARI", MOON),
    26: ("UMAR SIRF", "26 SAAL", RED),
    30: ("SAMARTHAK", "NIDAR KEHTE HAIN", RED),
    34: ("SADHU AUR", "NETA", MOON),
    37: ("MUKHYAMANTRI", "2017", RED),
    42: ("DUSRI", "TERM", RED),
    43: ("PAHAD SE", "SHURUAAT", MOON),
}

STAMPS = {11: "BSc GANIT", 46: "MAJBOOT NETA?", 47: "SAWAAL?"}


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="night")

    # blood-red routes between heroes
    for a in range(1, 48):
        film.add(Route(POS[a], POS[a + 1], t_in=L(a + 1) - 0.25, dur=0.6,
                       bend=-0.08, width=14, rgb=(120, 30, 30)))

    # photo prints with red labels
    for line, (key, label) in PHOTOS.items():
        x, y = POS[line]
        film.add(Print(key, x, y - 150, 4300, rot=-1.5 if line % 2 else 1.5,
                       t_in=L(line) + 0.05, label=label, label_t=L(line) + 0.5))

    # cards
    for line, (title, lines) in CARDS.items():
        x, y = POS[line]
        film.add(Card(x, y, CARD_W, CARD_H, L(line) + 0.05, title=title, lines=lines,
                      accent=RED, title_size=280, body_size=150))

    # big type hits
    for line, (top, bottom, rgb) in BIG.items():
        x, y = POS[line]
        film.add(BigText(top, x, y - 420, 700, L(line) - 0.1, rgb=CREAM, type_on=0.7))
        film.add(BigText(bottom, x, y + 420, 760, L(line) + 0.55, rgb=rgb, type_on=0.7, hit=0.5))
        film.add(PenMark("underline", x, y + 900, 4400, 60,
                         t_in=L(line) + 1.2, dur=0.5, width=34, rgb=RED))

    # stamps slam over their cells
    for line, text in STAMPS.items():
        x, y = POS[line]
        film.add(BigText(text, x, y - 650, 300, L(line) - 0.1, rgb=MOON))
        film.add(Stamp(text, x, y + 250, size=420, rot=-9, t_in=L(line) + 0.7, rgb=RED))

    # 48 final line and title in the last cell
    x, y = POS[48]
    film.add(BigText("PAHAD SE SATTA TAK", x, y - 700, 640, L(48) - 0.1, rgb=CREAM, type_on=0.6))
    film.add(BigText("EK BADI KAHAANI", x, y - 60, 640, W(48, "कहानी") - 0.1, rgb=RED, type_on=0.6, hit=0.6))
    film.add(BigText("YOGI ADITYANATH", x, y + 620, 250, E(48) + 0.2, rgb=MOON))

    # sound: clock into the cold open, heartbeat beds, risers into each
    # place, booms on the big reveals, shimmer on the full moon line
    film.cue("clock", 0.2, 0.5, dur=3.0)
    for line in (1, 19, 37):
        for k in range(3):
            film.cue("heartbeat", L(line) + k * 1.0, 0.75)
    for line in (7, 17, 27, 35, 43):
        film.cue("riser", L(line) - 1.6, 0.55, dur=1.5)
    for line in (3, 6, 20, 26, 37, 48):
        film.cue("boom", L(line) + 0.5, 0.6)
    film.cue("shimmer", L(24) + 0.4, 0.5)
    film.cue("drop", L(16) + 0.5, 0.5)
    film.cue("drop", L(26) + 0.5, 0.5)
    film.room_tone = [[0, film.duration]]

    # camera: slow hero to hero, then the whole board
    film.shot(0.0, *POS[1], 0.42, rot=-1.0)
    for line in range(1, 49):
        x, y = POS[line]
        z = 0.5 if line in PHOTOS else 0.58
        film.shot(L(line) + 0.45, x, y + 120, z, rot=-0.5 if line % 2 else 0.5)
        film.shot(E(line) - 0.1, x + 260, y + 260, z * 0.94)
    film.shot(E(48) + 0.4, 0, 0, 0.115, radius=34000, strength=0.12)
    film.shot(film.duration, 0, -300, 0.1, radius=36000, strength=0.1)
    return film
