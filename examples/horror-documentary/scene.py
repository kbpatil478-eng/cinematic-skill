"""Bharat Ki Darawni Jagahen: 3 minute Hindi horror documentary, night look.

One board, snake layout 6 x 8, camera travels hero to hero, then pulls
back to the whole board. Four AI-generated horror illustrations are
pinned as prints (labelled in credits as illustrations, not real
photos of the places). Blood red and moonlight on a near-black board,
deep booms, risers and heartbeat cues under the narration.
"""
from engine import BigText, Card, Film, PenMark, Print, Route, Stamp

RED = (205, 45, 40)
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

PHOTOS = {7: ("P01", "BHANGARH"), 17: ("P02", "SHANIWAR WADA"),
          27: ("P03", "DUMAS BEACH"), 35: ("P04", "KULDHARA")}

CARDS = {
    2: ("DIN MEIN AAM", ["Din mein aam jagah", "Raat mein kuch aur"]),
    4: ("RAHASYA", ["Aaj bhi rahasya", "Jawaab kisi ke paas nahi"]),
    5: ("KHAALI KILA", ["Kahin khaali kila", "Kahin sunsaan gaanv"]),
    8: ("SOLAHVI SADI", ["Solahvi sadi mein bana", "Rajasthan ka kila"]),
    9: ("BAZAAR MANDIR MAHAL", ["Kabhi bazaar tha", "Mandir aur mahal the"]),
    10: ("TOOTI DEEWAREIN", ["Aaj sirf khandhar", "Tooti deewarein bachi"]),
    12: ("KHAALI HO GAYA", ["Nagar khaali ho gaya", "Dheere dheere sab gaya"]),
    14: ("BOARD LAGA HAI", ["Kile ke bahar board", "Raat ko rukna manaa"]),
    15: ("AJEEB AWAAZEIN", ["Log kehte hain", "Raat ko awaazein aati hain"]),
    18: ("PESHWA BAJIRAO", ["Peshwa Bajirao ka samay", "Pune ka mahal"]),
    19: ("SHAAN AUR TAAKAT", ["Shaan ka darbaar", "Taakat ka kendra"]),
    21: ("NARAYANRAO", ["Yuva Peshwa", "Hatya kar di gayi"]),
    22: ("MADAD KI PUKAAR", ["Madad ke liye chillaye", "Kaha jaata hai"]),
    24: ("POORNIMA KI RAAT", ["Poornima ki raat", "Awaaz sunai deti hai"]),
    25: ("CHUP DEEWAREIN", ["Deewarein chup hain", "Aaj bhi khadi hain"]),
    28: ("DIN MEIN LOG", ["Din mein log aate hain", "Ghoomne phirne"]),
    29: ("SUNSAAN KINARA", ["Raat ko sunsaan", "Bilkul khaali kinara"]),
    31: ("SARGOSHIYAN", ["Hawa mein sargoshiyan", "Kaha jaata hai"]),
    32: ("NAAM PUKAAR", ["Koi naam pukaar raha hai", "Kuch logon ko laga"]),
    33: ("RAAT KI AWAAZ", ["Kutte bhonkte hain", "Ajeeb tarah se"]),
    36: ("PALIWAL PARIVAAR", ["Paliwal Brahman parivaar", "Yahan rehte the"]),
    38: ("MANTRI KA DAR", ["Mantri ke dar se", "Log chale gaye"]),
    40: ("KOI BAS NAHI PAAYA", ["Uske baad koi nahi", "Yahan bas nahi paaya"]),
    41: ("KHAALI GHAR", ["Khaali ghar khade hain", "Kataar mein aaj bhi"]),
    42: ("PURANI KAHAANI", ["Har darwaaza chhupata hai", "Ek purani kahaani"]),
    44: ("VIGYAAN", ["Har sawaal ka jawaab", "Vigyaan ke paas nahi"]),
    45: ("JAGAHEN ASLI HAIN", ["Jagahen asli hain", "Ye pakka hai"]),
    46: ("ITIHAAS ASLI HAI", ["Itihaas bhi asli hai", "Kahaani purani hai"]),
}

BIG = {
    1: ("RAAT KE", "BAARAH", RED),
    3: ("ANDHERA", "HOTE HI", MOON),
    6: ("DARAUNI", "JAGAHEN", RED),
    13: ("SURAJ DHALNE", "KE BAAD MANAA", RED),
    16: ("KOI NAHI", "JAANTA", MOON),
    20: ("EK RAAT", "KHOON KHARAABA", RED),
    23: ("KAAKA", "MUJHE BACHAAO", RED),
    26: ("KHAMOSHI", "BOLTI HAI", MOON),
    34: ("LOG", "DARTE HAIN", RED),
    37: ("EK RAAT MEIN", "KHAALI", RED),
    43: ("SACH", "YA DAR", MOON),
}

STAMPS = {11: "SHRAAP", 30: "SHAMSHAAN", 39: "SHRAAP", 47: "AKELE MAT JAANA"}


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
    film.add(BigText("HAR AWAAZ", x, y - 700, 640, L(48) - 0.1, rgb=CREAM, type_on=0.6))
    film.add(BigText("APNI NAHI HOTI", x, y - 60, 640, W(48, "आवाज़") - 0.1, rgb=RED, type_on=0.6, hit=0.6))
    film.add(BigText("BHARAT KI DARAUNI JAGAHEN", x, y + 620, 250, E(48) + 0.2, rgb=MOON))

    # sound: clock into the cold open, heartbeat beds, risers into each
    # place, booms on the big reveals, shimmer on the full moon line
    film.cue("clock", 0.2, 0.5, dur=3.0)
    for line in (1, 20, 23, 37, 47):
        for k in range(3):
            film.cue("heartbeat", L(line) + k * 1.0, 0.75)
    for line in (7, 17, 27, 35, 43):
        film.cue("riser", L(line) - 1.6, 0.55, dur=1.5)
    for line in (3, 6, 13, 30, 34, 48):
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
