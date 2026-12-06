"""WHY DO PEOPLE THINK JEWS ARE RICH? (about 78 s, 9:16)

One tall cork wall, read top to bottom in story order (the frame is portrait, so the camera
travels down the board): the question -> the 1179 church rule -> the one door left open ->
expulsions on a map of Europe -> Shylock -> the reality (Pale of Settlement, New York tenements)
-> the forged Protocols and the Nazi years -> Israel today -> back to the question, struck out.
Times come from the voiceover (doc.L line start, doc.E line end, doc.W spoken word).
World units are 4K px at zoom 1; a 1080x1920 frame shows 3840 x 6827 world px at zoom 1.
"""
from engine import (HILITE, RUST, BigText, Card, Counter, Film, GeoMap, PenMark, Print, RegionFill,
                    Stamp, XMarker)

CREAM = (244, 238, 226)
DARK = (30, 26, 22)
RED = (178, 34, 28)
MAPY = 29000                    # map of Europe in the middle of the board
K = 16000


def build_film(doc):
    L, E, W = doc.L, doc.E, doc.W
    film = Film(doc.duration, fps=30, look="wall")
    def shot(t, x, y, zoom, rot=0.0, **kw):          # heroes a bit bigger on a phone
        film.shot(t, x, y, zoom * 1.15, rot, **kw)

    # ======================================== 1-2  THE QUESTION, THEN 1179
    film.add(BigText("WHY DO PEOPLE", 0, -1500, 560, L(1) - 0.05, rgb=CREAM, type_on=0.35))
    film.add(BigText("THINK JEWS", 0, -760, 560, W(1, "think") - 0.1, rgb=CREAM, type_on=0.3))
    film.add(BigText("ARE RICH?", 0, 20, 600, W(1, "rich") - 0.15, bar=HILITE, bar_h=0.92, rgb=DARK, shadow=False))
    film.add(BigText("1179", 0, 1650, 1300, W(2, "eleven") - 0.1, rgb=CREAM, type_on=0.4))
    shot(0.0, 0, -700, 0.95, -0.6)
    shot(E(1) - 0.1, 0, -500, 0.9, -0.3)
    shot(W(2, "eleven") + 0.25, 0, 900, 0.82, 0.3)
    shot(E(2) + 0.2, 0, 1300, 0.86, 0.5)

    # ======================================== 3-7  ONE DOOR LEFT OPEN
    film.add(Print("P01", 0, 5700, 2900, rot=-1.5, t_in=L(3) + 0.05, label="CHURCH CANON LAW · 12TH CENTURY", label_t=W(3, "law")))
    film.add(Stamp("FORBIDDEN", 150, 5600, size=430, rot=-9, t_in=W(3, "banned") - 0.05))
    film.add(BigText("LENDING AT INTEREST", 0, 7900, 330, W(3, "lending") - 0.1, rgb=CREAM))
    shot(L(3) + 0.4, 0, 5900, 1.0, -0.8)
    shot(W(3, "lending"), 0, 6500, 0.92, -0.4)
    shot(E(3), 0, 6700, 0.9, -0.3)

    film.add(Print("P02", 0, 10500, 2500, rot=1.8, t_in=L(4) + 0.05, label="EDWARD I OF ENGLAND", label_t=W(4, "kings")))
    shot(L(4) + 0.35, 0, 10400, 1.02, 0.6)
    shot(E(4), 0, 10600, 1.06, 0.8)

    film.add(Card(-1050, 13600, 1900, 1150, L(5) + 0.1, title="GUILDS", lines=["Craft trades"], accent=RED, title_size=300, body_size=130))
    film.add(Card(1050, 13600, 1900, 1150, W(5, "owning") - 0.3, title="LAND", lines=["Farming, estates"], accent=RED, title_size=300, body_size=130))
    film.add(PenMark("strike", -1050, 13600, 1700, 80, t_in=W(5, "guilds") + 0.1, dur=0.35, width=70, rgb=RED))
    film.add(PenMark("strike", 1050, 13600, 1700, 80, t_in=W(5, "land") + 0.05, dur=0.35, width=70, rgb=RED, seed=3))
    film.add(BigText("NO GUILDS · NO LAND", 0, 14800, 320, W(5, "land") + 0.15, rgb=CREAM))
    shot(L(5) + 0.4, 0, 13900, 0.8, -0.4)
    shot(E(5), 0, 14200, 0.82, -0.2)

    film.add(Card(0, 16800, 2700, 1350, L(6) + 0.1, title="MONEYLENDING", lines=["Allowed"], accent=HILITE, title_size=230, body_size=150))
    film.add(PenMark("ellipse", 0, 16800, 3300, 1900, t_in=W(6, "few") - 0.1, dur=0.6, width=30, rgb=HILITE, seed=5))
    film.add(BigText("ONE DOOR LEFT", 0, 18300, 440, W(6, "open") - 0.2, bar=HILITE, bar_h=0.92, rgb=DARK, shadow=False))
    shot(L(6) + 0.4, 0, 17200, 0.98, 0.4)
    shot(E(6) + 0.1, 0, 17600, 0.95, 0.6)

    film.add(Print("P03", 0, 21300, 2700, rot=-1.2, t_in=L(7) + 0.05, label="HEBREW BIBLE · SPAIN, 1476", label_t=W(7, "read")))
    film.add(BigText("READ · WRITE · COUNT", 0, 24700, 330, W(7, "literacy") - 0.15, rgb=CREAM))
    shot(L(7) + 0.4, 0, 21200, 1.0, -0.6)
    shot(W(7, "literacy"), 0, 22600, 0.88, -0.3)
    shot(E(7), 0, 22800, 0.86, -0.2)

    # ======================================== 8-10  TAXED, EXPELLED, STAGED
    eu = film.add(GeoMap(doc.map("europe"), K, origin=(0, MAPY), look="period"))
    london, toledo = eu.place("London"), eu.place("Toledo")
    film.add(RegionFill(eu, ["United Kingdom"], RUST, W(9, "England") - 0.1))
    film.add(RegionFill(eu, ["Spain"], RUST, W(9, "Spain") - 0.1))
    film.add(XMarker(*london, "ENGLAND · 1290", t_in=W(9, "England"), side="right", size=3.0, label_size=170))
    film.add(XMarker(*toledo, "SPAIN · 1492", t_in=W(9, "Spain"), side="right", size=3.0, label_size=170))
    film.add(Stamp("EXPELLED", london[0] + 400, london[1] + 900, size=300, rot=-7, t_in=W(9, "twelve") + 0.1))
    film.add(Stamp("EXPELLED", toledo[0] + 400, toledo[1] + 900, size=300, rot=6, t_in=W(9, "fourteen") + 0.2))
    film.add(Print("P04", 0, MAPY + 5600, 2000, rot=1.4, t_in=W(9, "fourteen") + 0.3, label="ALHAMBRA DECREE · 1492", label_t=W(9, "fourteen") + 0.6))
    shot(L(8) + 0.5, 0, MAPY, 0.52, 0.0)                         # wide: the map
    shot(E(8), 0, MAPY - 300, 0.55, 0.2)
    shot(W(9, "England") + 0.2, london[0] + 1600, london[1] + 300, 0.85, 0.4)
    shot(W(9, "Spain") + 0.2, toledo[0] + 1700, toledo[1] + 1400, 0.7, -0.3)
    shot(E(9) + 0.3, 0, MAPY + 5200, 0.85, 0.3)

    film.add(Print("P05", 0, 38800, 2400, rot=-1.6, t_in=L(10) + 0.05, label="SHYLOCK · 1600", label_t=W(10, "Shylock") - 0.1))
    film.add(BigText("1600", 0, 36900, 520, W(10, "sixteen") - 0.1, rgb=CREAM))
    shot(L(10) + 0.5, 0, 38000, 0.95, -0.5)
    shot(W(10, "Shylock"), 0, 38900, 1.05, -0.8)

    # ======================================== 11-13  THE REALITY
    film.add(BigText("MOST WERE", 0, 42300, 640, L(11) - 0.05, rgb=CREAM))
    film.add(BigText("NEVER RICH", 0, 43100, 700, W(11, "never") - 0.1, bar=HILITE, bar_h=0.92, rgb=DARK, shadow=False))
    shot(L(11) + 0.2, 0, 42700, 0.98, 0.3)
    shot(E(11), 0, 42800, 0.95, 0.4)

    film.add(Print("P06", 0, 47000, 3000, rot=1.0, t_in=L(12) + 0.05, label="PALE OF SETTLEMENT · 1884 MAP", label_t=W(12, "Pale")))
    film.add(Counter(0, 49900, 560, 5, W(12, "millions") - 0.1, dur=0.8, suffix=" MILLION", caption="JEWS IN THE RUSSIAN EMPIRE · 1897 CENSUS"))
    shot(L(12) + 0.4, 0, 46900, 0.95, -0.4)
    shot(W(12, "millions"), 0, 48300, 0.85, -0.2)
    shot(E(12), 0, 48700, 0.86, 0.0)

    film.add(Print("P07", 0, 53800, 3300, rot=-1.0, t_in=L(13) + 0.05, label="NEW YORK · 1895 · PHOTO: JACOB RIIS", label_t=W(13, "tenements") - 0.2))
    shot(L(13) + 0.35, 0, 53700, 0.98, 0.5)
    shot(E(13) + 0.3, 0, 53900, 1.04, 0.7)

    # ======================================== 14-16  THE WEAPON, AND TODAY
    film.add(BigText("1903", 0, 56400, 640, W(14, "nineteen") - 0.1, rgb=CREAM))
    film.add(Print("P08", 0, 58900, 2300, rot=1.5, t_in=W(14, "pamphlet") - 0.15, label="THE 'PROTOCOLS' · 1905 BOOK", label_t=W(14, "pamphlet")))
    film.add(Stamp("FORGED", 100, 58800, size=480, rot=-10, t_in=W(14, "forged") - 0.05, rgb=RED))
    shot(L(14) + 0.3, 0, 57200, 0.9, -0.4)
    shot(W(14, "forged") + 0.15, 0, 58800, 1.02, -0.7)
    shot(E(14), 0, 59100, 1.0, -0.5)

    film.add(BigText("1933–1945", 0, 62300, 820, L(15) - 0.05, rgb=(220, 60, 50), type_on=0.4))
    shot(L(15) + 0.3, 0, 62300, 0.95, 0.2)
    shot(E(15) + 0.5, 0, 62400, 1.0, 0.0)

    film.add(BigText("ISRAEL TODAY", 0, 65200, 540, L(16) - 0.05, rgb=CREAM))
    film.add(Card(0, 67000, 3100, 1300, W(16, "highest") - 0.3, title="TOP POVERTY RATES", lines=["Among OECD countries"], accent=RED, title_size=215, body_size=150))
    shot(L(16) + 0.35, 0, 65800, 0.95, 0.4)
    shot(E(16), 0, 66500, 0.93, 0.6)

    # ======================================== 17-18  BACK TO THE QUESTION
    film.add(PenMark("strike", 0, 20, 3000, 90, t_in=W(17, "money") - 0.1, dur=0.45, width=110, rgb=RED, seed=9))
    shot(L(17) + 0.9, 0, -300, 0.85, 0.0)                         # whip back up to the question
    shot(W(17, "money") + 0.2, 0, -200, 0.9, -0.2)
    shot(L(18) + 0.4, 0, 1500, 0.55, 0.0)
    shot(film.duration, 0, 3000, 0.42, 0.0, radius=12000, strength=0.15)

    film.fade_in, film.fade_out = 0.4, 1.6
    return film
