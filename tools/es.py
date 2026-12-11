import re
TYPES = [("earrings", "Aretes", "mp"), ("earring", "Aretes", "mp"), ("studs", "Broqueles", "mp"), ("ring", "Anillo", "m"), ("necklace", "Collar", "m"),
         ("bracelets", "Pulsera", "f"), ("bracelet", "Pulsera", "f"), ("pendants", "Dije", "m"), ("pendant", "Dije", "m"), ("choker", "Choker", "m")]
NOUNS = [
 ("mother-of-pearl", "nácar", "m"), ("lab-grown diamond", "diamante de laboratorio", "m"),
 ("pink sapphires", "zafiros rosas", "mp"), ("blue sapphires", "zafiros azules", "mp"), ("pink sapphire", "zafiro rosa", "m"), ("blue sapphire", "zafiro azul", "m"),
 ("black sapphire", "zafiro negro", "m"), ("yellow sapphire", "zafiro amarillo", "m"), ("rainbow sapphire", "zafiros arcoíris", "mp"), ("multicolor sapphire", "zafiro multicolor", "m"),
 ("orange sapphire", "zafiro naranja", "m"), ("sapphires", "zafiros", "mp"), ("sapphire", "zafiro", "m"),
 ("emeralds", "esmeraldas", "fp"), ("emerald", "esmeralda", "f"), ("diamonds", "diamantes", "mp"), ("diamond", "diamante", "m"), ("ruby", "rubí", "m"),
 ("turquoise", "turquesa", "f"), ("paraiba tourmaline", "turmalina paraíba", "f"), ("mixed tourmaline", "turmalina mixta", "f"), ("tourmaline", "turmalina", "f"),
 ("aquamarine", "aguamarina", "f"), ("coral", "coral", "m"), ("tanzanite", "tanzanita", "f"), ("rubellite", "rubelita", "f"), ("peridot", "peridoto", "m"),
 ("amethyst", "amatista", "f"), ("opal", "ópalo", "m"), ("blue topaz", "topacio azul", "m"), ("topaz", "topacio", "m"), ("spinel", "espinela", "f"),
 ("kunzite", "kunzita", "f"), ("tsavorite", "tsavorita", "f"), ("onyx", "ónix", "m"), ("malachite", "malaquita", "f"), ("pearl", "perla", "f"), ("gemstone", "gema", "f"),
 ("platinum", "platino", "m"), ("white gold", "oro blanco", "m"), ("yellow gold", "oro amarillo", "m"), ("rose gold", "oro rosa", "m"), ("gold", "oro", "m"), ("blue stone", "piedra azul", "f"),
 ("clover", "trébol", "m"), ("heart", "corazón", "m"), ("flowers", "flores", "fp"), ("flower", "flor", "f"), ("fish", "pez", "m"), ("leaf", "hoja", "f"), ("moon", "luna", "f"),
 ("star", "estrella", "f"), ("cross", "cruz", "f"), ("drops", "gotas", "fp"), ("ball", "bola", "f"), ("baguette", "baguette", "m"), ("solitaire", "solitario", "m"), ("halo", "halo", "m"),
 ("pavé", "pavé", "m"), ("chain", "cadena", "f"), ("fringe", "flecos", "mp"), ("link", "eslabones", "mp"), ("cluster", "racimo", "m"), ("charm", "dije", "m"),
 ("shapes", "formas", "fp"), ("center", "centro", "m"),
 ("band", "banda", "f"), ("tennis", "tenis", "x"), ("eternity", "eternidad", "f"), ("illusion", "ilusión", "f"), ("cascade", "cascada", "f"), ("bangle", "brazalete rígido", "m"),
 ("ear cuff", "ear cuff", "m"), ("enamel", "esmalte", "m"), ("ceramic", "cerámica", "f"),
]
ADJ = {"pink": ("rosa", "rosa"), "blue": ("azul", "azul"), "black": ("negro", "negra"), "yellow": ("amarillo", "amarilla"), "white": ("blanco", "blanca"),
 "multicolor": ("multicolor", "multicolor"), "colombian": ("colombiano", "colombiana"), "wide": ("ancho", "ancha"), "small": ("pequeño", "pequeña"),
 "large": ("grande", "grande"), "long": ("largo", "larga"), "open": ("abierto", "abierta"), "wavy": ("ondulado", "ondulada"), "curved": ("curvo", "curva"),
 "rectangular": ("rectangular", "rectangular"), "round": ("redondo", "redonda"), "oval": ("oval", "oval"), "square": ("cuadrado", "cuadrada"),
 "graduated": ("graduado", "graduada"), "articulated": ("articulado", "articulada"), "fluted": ("acanalado", "acanalada"), "rigid": ("rígido", "rígida"),
 "mixed": ("mixto", "mixta"), "double": ("doble", "doble"), "triple": ("triple", "triple"), "natural": ("natural", "natural"), "fancy": ("de fantasía", "de fantasía"),
 "beaded": ("de cuentas", "de cuentas"), "double-halo": ("de doble halo", "de doble halo"), "double-border": ("de doble borde", "de doble borde"),
 "three-strand": ("de tres hilos", "de tres hilos"), "multi-row": ("de varias filas", "de varias filas"), "three-band": ("de tres bandas", "de tres bandas"),
 "three-dome": ("de tres domos", "de tres domos"), "mixed-cut": ("de corte mixto", "de corte mixto"), "half-eternity": ("de media eternidad", "de media eternidad"),
 "inside-out": ("inside-out", "inside-out")}
NUM = {"7": "7", "3": "3", "two": "dos", "three": "tres"}
SPECIAL = {
 "jai black diamond bracelet 5.8 ct": "Pulsera Jai de diamante negro 5.8 ct",
 "jai blue sapphire bracelet 5.8 ct (rose gold)": "Pulsera Jai de zafiro azul 5.8 ct (oro rosa)",
 "hand black diamond bracelet 5.8 ct": "Pulsera Mano de diamante negro 5.8 ct",
 "hand blue sapphire bracelet 5.8 ct (rose gold)": "Pulsera Mano de zafiro azul 5.8 ct (oro rosa)",
 "inside-out diamond hoop earrings": "Aretes de aro con diamantes por dentro y por fuera",
 "branching pear-tip earrings": "Aretes ramificados con puntas en pera",
 "coral enamel shield earrings": "Aretes escudo de esmalte coral",
 "emerald kite with pavé earrings": "Aretes de esmeralda en cometa con pavé",
 "pink enamel donut pendant": "Dije de dona de esmalte rosa",
 "pink sapphire ice cream cone pendant": "Dije de cono de helado de zafiro rosa",
 "hamsa evil eye pendant": "Dije de mano de Hamsa y ojo turco",
 "tubogas necklace with diamond drops": "Collar tubogas con gotas de diamante",
 "lariat necklace with 3 diamonds": "Collar lariat con 3 diamantes",
 "wrap ring with pear diamond": "Anillo envolvente con diamante en forma de pera",
 "open bezel mixed-cut ring": "Anillo abierto de bisel con corte mixto",
 "pear wing pavé climber earrings": "Aretes trepadores en forma de ala con peras y pavé",
 "wing studs": "Broqueles en forma de ala",
 "marquise drop earrings with fringe": "Aretes colgantes marquise con flecos",
 "marquise earrings with chain fringe": "Aretes marquise con flecos de cadena",
 "3-petal clover earrings": "Aretes de trébol de 3 pétalos",
 "crossover bypass ring": "Anillo cruzado",
 "crossover drop earrings with solitaire": "Aretes colgantes cruzados con solitario",
 "rigid bypass bracelet": "Pulsera rígida cruzada",
 "princess and pear necklace": "Collar de cortes princesa y pera",
 "graduated diamond necklace with fancy shapes": "Collar de diamantes graduados con cortes de fantasía",
 "fancy yellow diamond necklace": "Collar de diamantes amarillos de fantasía",
 "ear cuff 14k yellow gold": "Ear cuff de oro amarillo 14K",
 "pavé diamond ear cuff": "Ear cuff de diamantes con pavé",
 "sapphire moon and star pendant": "Dije de luna y estrella de zafiro",
 "round solitaire earrings, 1 ct each": "Aretes solitario redondos, 1 ct cada uno",
 "14k yellow gold 5-diamond ring": "Anillo de oro amarillo 14K con 5 diamantes",
 "blue sapphire sapphire diamond ring": "Anillo de zafiro azul y diamante",
 "bangle bracelet with pavé section": "Brazalete rígido con sección de pavé",
 "omega pavé necklace": "Collar omega con pavé",
 "curved rectangular multi-row earrings": "Aretes curvos rectangulares de varias filas",
}

def tok(s):
    return re.findall(r"\(|\)|,|[\w.'’-]+", s)

def tr_title(t):
    key = t.lower().strip()
    if key in SPECIAL: return SPECIAL[key]
    s = key.replace("rivi¨re", "rivière")
    # tokenize multiword first
    toks = tok(s)
    out = []; i = 0; items = []
    # items: list of (kind, text, gender)
    ty = None
    words = []
    while i < len(toks):
        w = toks[i]
        # type
        hit = None
        for en, es, g in TYPES:
            if w == en:
                hit = (es, g); break
        if hit and ty is None:
            ty = hit; words.append(("TYPE",)); i += 1; continue
        # phrases
        ph = None
        for en, es, g in NOUNS:
            parts = en.split()
            if toks[i:i+len(parts)] == parts:
                ph = ("N", es, g, en); break
        if ph:
            words.append(ph); i += len(en.split()); continue
        if w in ADJ:
            words.append(("A", w)); i += 1; continue
        if w in ("with", "and", "in", "of", "each", "side", "front", "cut"):
            words.append(("C", w)); i += 1; continue
        words.append(("X", w)); i += 1
    return words, ty

def gidx(g): return 1 if g in ("f", "fp") else 0

def render(words, ty):
    # split by connectors
    # produce segments
    segs = [[]]; conns = []
    for w in words:
        if w[0] == "C" and w[1] in ("with", "and", "in", "of"):
            conns.append(w[1]); segs.append([])
        elif w[0] == "TYPE":
            continue
        else:
            segs[-1].append(w)
    return segs, conns

def seg_render(seg, head_g, is_head_seg, color_pos="after"):
    """render a segment; returns (text, gender of head noun within)"""
    nouns = [w for w in seg if w[0] == "N"]
    adjs = [w for w in seg if w[0] == "A"]
    xs = [w for w in seg if w[0] == "X"]
    return nouns, adjs, xs

def translate(t):
    key = t.lower().strip()
    if key in SPECIAL: return SPECIAL[key]
    words, ty = tr_title(t)
    if ty is None:
        return None
    unknown = [w for w in words if w[0] == "X" and not re.fullmatch(r"[\d.,]+|ct|k|\d+k|g|\(.*\)|\(|\)|,", w[1])]
    segs, conns = render(words, ty)
    # head segment: the one containing TYPE? determine position of TYPE
    idx_type = [k for k, w in enumerate(words) if w[0] == "TYPE"][0]
    # segment index of type = number of connectors before it
    before = sum(1 for w in words[:idx_type] if w[0] == "C" and w[1] in ("with", "and", "in", "of"))
    hs = before
    tg = ty[1]
    parts = []
    head_pre = []; head_post = []
    for a in [w for w in segs[hs] if w[0] == "A"]:
        es = ADJ[a[1]][gidx(tg)]
        if a[1] in ("pink", "blue", "black", "yellow", "white", "round", "oval", "pear", "square", "rectangular", "fancy"):
            head_post.append(es) if a[1] in ("pink","blue") else head_pre.append(es)
        elif es.startswith("de "):
            head_post.append(es)
        else:
            head_pre.append(es)
    nouns_h = [w for w in segs[hs] if w[0] == "N"]
    xs_h = [w[1] for w in segs[hs] if w[0] == "X"]
    hn = " ".join(n[1] for n in nouns_h)
    # numbers like 7 before noun
    num = ""
    if xs_h and xs_h[0] in ("7", "3"):
        num = xs_h[0] + " "; xs_h = xs_h[1:]
    core = ty[0]
    if head_pre: core += " " + " ".join(head_pre)
    if hn: core += " de " + num + hn
    elif num: core += " " + num.strip()
    if head_post: core += " " + " ".join(head_post)
    if xs_h: core += " " + " ".join(x.upper() if re.fullmatch(r"\d+k", x) else x for x in xs_h)
    # other segments
    tail = []
    for k in range(len(segs)):
        if k == hs: continue
        seg = segs[k]; conn = conns[k-1] if k > 0 else ""
        nouns = [w for w in seg if w[0] == "N"]; adjs = [w for w in seg if w[0] == "A"]; xs = [w[1] for w in seg if w[0] == "X"]
        txt = ""
        if nouns:
            nn = []
            for j, n in enumerate(nouns):
                pass
            nn = " y ".join(n[1] for n in nouns)
            pre = []; post = []
            g = nouns[0][2]
            for a in adjs:
                es = ADJ[a[1]][gidx(g)]
                if es.startswith("de ") or a[1] in ("pink", "blue", "black", "yellow", "white", "multicolor", "colombian"): post.append(es)
                else: pre.append(es)
            txt = (" ".join(pre) + " " if pre else "") + nn + (" " + " ".join(post) if post else "")
        elif adjs:
            txt = " ".join(ADJ[a[1]][0] for a in adjs)
        if xs: txt = (txt + " " if txt else "") + " ".join(x.upper() if re.fullmatch(r"\d+k", x) else x for x in xs)
        es_conn = {"with": "con", "and": "y", "in": "en", "of": "de", "": ""}[conn]
        if k < hs and conn == "":
            es_conn = "de"
        tail.append((es_conn, txt))
    res = core
    for c, x in tail:
        res += " " + (c + " " if c else "") + x
    res = re.sub(r"\s+", " ", res).strip()
    res = res.replace("( ", "(").replace(" )", ")")
    res = re.sub(r"\s+,", ",", res)
    return res[0].upper() + res[1:], unknown
