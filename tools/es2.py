import re
TYPE = {"ring": ("Anillo", "m"), "rings": ("Anillo", "m"), "earrings": ("Aretes", "mp"), "necklace": ("Collar", "m"), "bracelet": ("Pulsera", "f"),
        "bracelets": ("Pulsera", "f"), "pendant": ("Dije", "m"), "pendants": ("Dije", "m"), "choker": ("Choker", "m"), "studs": ("Broqueles", "mp")}
GEM = {  # key: (singular, gender, plural)
 "diamond": ("diamante", "m", "diamantes"), "emerald": ("esmeralda", "f", "esmeraldas"), "sapphire": ("zafiro", "m", "zafiros"), "ruby": ("rubí", "m", "rubíes"),
 "turquoise": ("turquesa", "f", "turquesas"), "tourmaline": ("turmalina", "f", "turmalinas"), "aquamarine": ("aguamarina", "f", "aguamarinas"), "coral": ("coral", "m", "corales"),
 "tanzanite": ("tanzanita", "f", "tanzanitas"), "rubellite": ("rubelita", "f", "rubelitas"), "peridot": ("peridoto", "m", "peridotos"), "amethyst": ("amatista", "f", "amatistas"),
 "opal": ("ópalo", "m", "ópalos"), "topaz": ("topacio", "m", "topacios"), "spinel": ("espinela", "f", "espinelas"), "kunzite": ("kunzita", "f", "kunzitas"),
 "tsavorite": ("tsavorita", "f", "tsavoritas"), "onyx": ("ónix", "m", "ónix"), "malachite": ("malaquita", "f", "malaquitas"), "pearl": ("perla", "f", "perlas"),
 "gemstone": ("gema", "f", "gemas"), "baguette": ("baguette", "m", "baguettes"), "stone": ("piedra", "f", "piedras"),
}
METAL = {"platinum": "platino", "gold": "oro", "white gold": "oro blanco", "yellow gold": "oro amarillo", "rose gold": "oro rosa"}
MAT = {"ceramic": ("cerámica", "f"), "enamel": ("esmalte", "m"), "mother-of-pearl": ("nácar", "m")}
SHAPE = {"pear": "en forma de pera", "round": "redondo", "oval": "oval", "marquise": "marquise", "kite": "en forma de cometa", "square": "cuadrado", "rectangular": "rectangular"}
COLOR = {"pink": ("rosa", "rosa", "rosas", "rosas"), "blue": ("azul", "azul", "azules", "azules"), "black": ("negro", "negra", "negros", "negras"),
 "yellow": ("amarillo", "amarilla", "amarillos", "amarillas"), "white": ("blanco", "blanca", "blancos", "blancas"), "multicolor": ("multicolor", "multicolor", "multicolores", "multicolores"),
 "rainbow": ("arcoíris", "arcoíris", "arcoíris", "arcoíris"), "orange": ("naranja", "naranja", "naranjas", "naranjas"), "colombian": ("colombiano", "colombiana", "colombianos", "colombianas")}
HEADADJ = {"wide": ("ancho", "ancha", "anchos", "anchas"), "small": ("pequeño", "pequeña", "pequeños", "pequeñas"), "large": ("grande", "grande", "grandes", "grandes"),
 "long": ("largo", "larga", "largos", "largas"), "open": ("abierto", "abierta", "abiertos", "abiertas"), "wavy": ("ondulado", "ondulada", "ondulados", "onduladas"),
 "curved": ("curvo", "curva", "curvos", "curvas"), "graduated": ("graduado", "graduada", "graduados", "graduadas"), "articulated": ("articulado", "articulada", "articulados", "articuladas"),
 "fluted": ("acanalado", "acanalada", "acanalados", "acanaladas"), "rigid": ("rígido", "rígida", "rígidos", "rígidas"), "rectangular": ("rectangular",) * 4, "square": ("cuadrado", "cuadrada", "cuadrados", "cuadradas")}
STYLE = {"tennis": "tenis", "rivière": "rivière", "illusion": "ilusión", "omega": "omega", "rolo": "rolo", "tubogas": "tubogas"}
STYLE_DE = {"eternity": "de eternidad", "half-eternity": "de media eternidad", "beaded": "de cuentas", "graduated": None}
MODIF = {"halo": "con halo", "double-halo": "con doble halo", "double halo": "con doble halo", "double-border": "con doble borde", "solitaire": "solitario",
 "drop": "colgantes", "drops": "con gotas", "cluster": "en racimo", "pavé": "con pavé", "climber": "trepadores", "stud": "tipo broquel", "huggie": "huggie",
 "band": "de banda", "bypass": "cruzado", "crossover": "cruzado", "cascade": "en cascada", "link": "de eslabones", "wrap": "envolvente", "cuff": "ear cuff"}
SPECIAL = {
 "jai black diamond bracelet 5.8 ct": "Pulsera Jai de diamante negro 5.8 ct",
 "jai blue sapphire bracelet 5.8 ct (rose gold)": "Pulsera Jai de zafiro azul 5.8 ct (oro rosa)",
 "hand black diamond bracelet 5.8 ct": "Pulsera Mano de diamante negro 5.8 ct",
 "hand blue sapphire bracelet 5.8 ct (rose gold)": "Pulsera Mano de zafiro azul 5.8 ct (oro rosa)",
 "inside-out diamond hoop earrings": "Aretes de aro con diamantes por dentro y por fuera",
 "branching pear-tip earrings": "Aretes ramificados con puntas en forma de pera",
 "coral enamel shield earrings": "Aretes de escudo de esmalte coral",
 "emerald kite with pavé earrings": "Aretes de esmeralda en forma de cometa con pavé",
 "pink enamel donut pendant": "Dije de dona de esmalte rosa",
 "pink sapphire ice cream cone pendant": "Dije de cono de helado con zafiros rosas",
 "hamsa evil eye pendant": "Dije de mano de Hamsa y ojo turco",
 "tubogas necklace with diamond drops": "Collar tubogas con gotas de diamante",
 "lariat necklace with 3 diamonds": "Collar lariat con 3 diamantes",
 "wrap ring with pear diamond": "Anillo envolvente con diamante en forma de pera",
 "open bezel mixed-cut ring": "Anillo abierto con bisel y corte mixto",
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
 "sapphire moon and star pendant": "Dije de luna y estrella con zafiros",
 "round solitaire earrings, 1 ct each": "Aretes solitario redondos, 1 ct cada uno",
 "14k yellow gold 5-diamond ring": "Anillo de oro amarillo 14K con 5 diamantes",
 "blue sapphire sapphire diamond ring": "Anillo de zafiro azul y diamante",
 "bangle bracelet with pavé section": "Brazalete rígido con sección de pavé",
 "omega pavé necklace": "Collar omega con pavé",
 "curved rectangular multi-row earrings": "Aretes curvos rectangulares de varias filas",
 "diamond diamond earrings": "Aretes de diamante", "diamond diamond ring": "Anillo de diamante",
 "emerald diamond diamond earrings": "Aretes de esmeralda y diamante", "emerald diamond diamond ring": "Anillo de esmeralda y diamante",
 "7 pear diamond necklace": "Collar de 7 diamantes en forma de pera",
 "beaded choker with diamond section": "Choker de cuentas con sección de diamantes",
 "beaded necklace with diamond section": "Collar de cuentas con sección de diamantes",
 "articulated fish charm necklace": "Collar articulado con dije de pez",
 "articulated fish pendant": "Dije articulado de pez",
 "diamond front necklace": "Collar con diamantes al frente",
 "three oval turquoise bracelet": "Pulsera de tres turquesas ovales",
 "two oval turquoise bracelet": "Pulsera de dos turquesas ovales",
 "rigid three-dome pink sapphire bracelet": "Pulsera rígida de tres domos con zafiros rosas",
 "rivière center graduated choker": "Choker rivière graduado al centro",
 "long cascade with drop earrings": "Aretes largos en cascada con gota",
 "three-strand pear earrings": "Aretes de tres hilos con peras",
 "diamond yellow gold choker": "Choker de diamantes en oro amarillo",
 "rigid pavé yellow gold choker": "Choker rígido con pavé en oro amarillo",
 "multicolor bracelet with emeralds and pavé": "Pulsera multicolor con esmeraldas y pavé",
 "pavé ball necklace with emerald": "Collar de bolas con pavé y esmeralda",
 "tennis necklace with heart center": "Collar tenis con corazón al centro",
 "solitaire platinum 0.50ct earrings": "Aretes solitario de platino 0.50 ct",
 "lab-grown diamond studs 4.00 ct": "Broqueles de diamante de laboratorio 4.00 ct",
 "lab-grown diamond studs 5.00 ct": "Broqueles de diamante de laboratorio 5.00 ct",
 "lab-grown diamond studs 6.00 ct": "Broqueles de diamante de laboratorio 6.00 ct",
 "mother-of-pearl clover necklace": "Collar de trébol de nácar",
}

SPECIAL.update({'aquamarine earrings with pink halo': 'Aretes de aguamarina con halo rosa', 'emerald earrings with pink halo': 'Aretes de esmeralda con halo rosa', 'beaded necklace with oval solitaire': 'Collar de cuentas con solitario oval', 'blue ceramic bracelet with diamonds': 'Pulsera de cerámica azul con diamantes', 'marquise with side stones ring': 'Anillo marquise con piedras laterales', 'mixed-cut climber earrings': 'Aretes trepadores de corte mixto', 'mixed-cut diamond bracelet': 'Pulsera de diamantes de corte mixto', 'multicolor hoop earrings': 'Aretes de aro multicolor', 'pavé ring with yellow heart charm': 'Anillo con pavé y dije de corazón amarillo', 'ring with yellow pear diamond charm': 'Anillo con dije de diamante amarillo en forma de pera', 'rectangular mixed-cut ring': 'Anillo rectangular de corte mixto', 'rigid beaded bracelet with diamonds': 'Pulsera rígida de cuentas con diamantes', 'rolo necklace with emerald solitaire': 'Collar rolo con solitario de esmeralda', 'rolo necklace with round solitaire': 'Collar rolo con solitario redondo', 'rose gold ring with pear diamonds': 'Anillo de oro rosa con diamantes en forma de pera', 'small diamond cross necklace': 'Collar pequeño de cruz con diamantes', 'three-band ring': 'Anillo de tres bandas', 'triple hoop earrings': 'Aretes de triple aro', 'triple pearl and diamond huggie earrings': 'Aretes huggie triples de perla y diamante', 'rivière necklace with turquoise flowers': 'Collar rivière con flores de turquesa', 'diamond heart necklace': 'Collar de corazón con diamantes', 'diamond leaf ring': 'Anillo de hoja con diamantes', 'baguette band ring in yellow gold': 'Anillo de banda con baguettes en oro amarillo', 'diamond band ring': 'Anillo de banda con diamantes', 'round emerald band ring': 'Anillo redondo de banda con esmeraldas', 'wide baguette and round diamond ring': 'Anillo ancho con baguettes y diamantes redondos', 'emerald baguette and diamond bracelet': 'Pulsera de esmeraldas, baguettes y diamantes', 'emerald and baguette in platinum ring': 'Anillo de esmeralda y baguette en platino', 'emerald and baguette stud earrings': 'Aretes tipo broquel de esmeralda y baguette', 'emerald and yellow sapphire hoop earrings': 'Aretes de aro de esmeralda y zafiro amarillo', 'ruby and emerald halo earrings': 'Aretes de rubí y esmeralda con halo', 'ruby and emerald hoop earrings with diamonds': 'Aretes de aro de rubí y esmeralda con diamantes', 'sapphire and diamond hoop earrings': 'Aretes de aro de zafiro y diamante', 'black sapphire and emerald halo earrings': 'Aretes de zafiro negro y esmeralda con halo', 'blue sapphire and emerald halo earrings': 'Aretes de zafiro azul y esmeralda con halo', 'blue sapphires and diamond necklace': 'Collar de zafiros azules y diamante', 'baguette and diamond flower earrings': 'Aretes de flor con baguettes y diamantes', 'marquise and round necklace': 'Collar de cortes marquise y redondo', 'rectangular pearl and diamond earrings': 'Aretes rectangulares de perla y diamante', 'oval baguette and halo stud earrings': 'Aretes tipo broquel ovales con baguette y halo', 'emerald with halo earrings': 'Aretes de esmeralda con halo', 'oval emerald with halo earrings': 'Aretes ovales de esmeralda con halo', 'oval emerald with halo necklace': 'Collar oval de esmeralda con halo', 'oval ruby with halo earrings': 'Aretes ovales de rubí con halo', 'oval ruby with halo ring': 'Anillo oval de rubí con halo', 'oval with halo earrings': 'Aretes ovales con halo', 'pink emerald with halo earrings': 'Aretes de esmeralda rosa con halo', 'rigid emerald with halo necklace': 'Collar rígido de esmeralda con halo', 'marquise with halo earrings': 'Aretes marquise con halo', 'malachite and diamond bracelet in rose gold': 'Pulsera de malaquita y diamante en oro rosa', 'onyx and diamond bracelet in rose gold': 'Pulsera de ónix y diamante en oro rosa', 'onyx and diamond bracelet in yellow gold': 'Pulsera de ónix y diamante en oro amarillo', 'sapphire hoop earrings with diamond cluster': 'Aretes de aro de zafiro con racimo de diamantes', 'pear double halo necklace': 'Collar en forma de pera con doble halo', 'pear cascade earrings': 'Aretes en cascada con peras', 'square illusion stud earrings': 'Aretes tipo broquel cuadrados de ilusión', 'illusion cluster stud earrings 3 ct': 'Aretes tipo broquel de ilusión en racimo 3 ct', 'illusion stud earrings 1.5 ct': 'Aretes tipo broquel de ilusión 1.5 ct', 'rivière graduated large white gold necklace': 'Collar rivière graduado grande en oro blanco', 'graduated white gold necklace (22.05 g)': 'Collar graduado de oro blanco (22.05 g)', 'drop climber earrings in white gold': 'Aretes trepadores colgantes en oro blanco', 'cluster halo diamond necklace': 'Collar de diamantes en racimo con halo', 'coral flower earrings with turquoise': 'Aretes de flor de coral con turquesa', 'pavé diamond clover necklace': 'Collar de trébol con diamantes y pavé', 'clover diamond bracelet in yellow gold': 'Pulsera de trébol con diamantes en oro amarillo', 'onyx clover necklace': 'Collar de trébol de ónix', 'onyx clover bracelet in rose gold': 'Pulsera de trébol de ónix en oro rosa', 'turquoise clover bracelet': 'Pulsera de trébol de turquesa', 'fluted clover bracelet in white gold': 'Pulsera acanalada de trébol en oro blanco', 'emerald eternity ring': 'Anillo de eternidad con esmeraldas', 'eternity platinum ring': 'Anillo de eternidad de platino', 'rigid diamond link bracelet': 'Pulsera rígida de eslabones con diamantes', 'rigid diamond link necklace': 'Collar rígido de eslabones con diamantes', 'huggie diamond earrings': 'Aretes huggie de diamante', 'pavé ball necklace with emerald': 'Collar de bolas con pavé y esmeralda', 'marquise climber earrings in yellow gold': 'Aretes trepadores marquise en oro amarillo', 'pink sapphire marquise bracelet': 'Pulsera marquise de zafiro rosa'})

def gi(g, pl=False):
    return {"m": 2 if pl else 0, "mp": 2, "f": 3 if pl else 1, "fp": 3}[g]

def join(items):
    items = [x for x in items if x]
    if len(items) <= 1: return "".join(items)
    return ", ".join(items[:-1]) + " y " + items[-1]

def tokens(s):
    return re.findall(r"\(|\)|,|\d+(?:\.\d+)?\s?ct|\d+(?:\.\d+)?\s?g|\d+k|[\w'’.-]+", s)

MULTI = ["lab-grown diamond", "mother-of-pearl", "white gold", "yellow gold", "rose gold", "double halo", "side stones", "paraiba tourmaline", "mixed tourmaline"]

def lex(s):
    t = tokens(s); out = []; i = 0
    while i < len(t):
        hit = None
        for m in MULTI:
            p = m.split()
            if t[i:i+len(p)] == p: hit = m; break
        if hit: out.append(hit); i += len(hit.split())
        else: out.append(t[i]); i += 1
    return out

def parse_np(toks, notes):
    """return dict: gems list of (text,gender,plural), mods, shapes, colors-on-gem handled, nums, unknown"""
    gems = []; mods = []; shapes = []; hadj = []; unk = []; num = None; extra_de = []
    i = 0; pending_color = None; lab = False; karat = []
    while i < len(toks):
        w = toks[i]
        if w in COLOR:
            # color attached to next gem?
            if i + 1 < len(toks) and (toks[i+1] in GEM or toks[i+1] == "sapphires"):
                pending_color = w; i += 1; continue
            unk.append(w); i += 1; continue
        if w in ("lab-grown diamond", "paraiba tourmaline", "mixed tourmaline"):
            nm = {"lab-grown diamond": ("diamante de laboratorio", "m"), "paraiba tourmaline": ("turmalina paraíba", "f"), "mixed tourmaline": ("turmalina mixta", "f")}[w]
            gems.append([nm[0], nm[1]]); pending_color = None; i += 1; continue
        if w in GEM or w == "sapphires":
            key = "sapphire" if w == "sapphires" else w
            sg, g, pl = GEM[key]; plural = w.endswith("s") and w not in ("onyx",) or w == "sapphires"
            name = pl if plural else sg; gg = (g + "p") if plural else g
            if w == "baguette": pass
            if pending_color:
                c = COLOR[pending_color][gi(gg)]; name = name + " " + c; pending_color = None
            if lab: name = name + " de laboratorio"; lab = False
            gems.append([name, gg]); i += 1; continue
        if w == "lab-grown":
            lab = True; i += 1; continue
        if w in SHAPE:
            shapes.append(SHAPE[w]); i += 1; continue
        if w in HEADADJ:
            hadj.append(w); i += 1; continue
        if w in STYLE:
            mods.append(("style", STYLE[w])); i += 1; continue
        if w in ("eternity", "half-eternity"):
            mods.append(("de", "eternidad" if w == "eternity" else "media eternidad")); i += 1; continue
        if w == "beaded":
            mods.append(("de", "cuentas")); i += 1; continue
        if w in MODIF:
            mods.append(("mod", MODIF[w], w)); i += 1; continue
        if w in METAL:
            mods.append(("metal", METAL[w])); i += 1; continue
        if w in MAT:
            gems.append([MAT[w][0], MAT[w][1]]); i += 1; continue
        if w in ("clover", "heart", "flower", "flowers", "leaf", "charm", "fringe", "chain"):
            nm = {"clover": ("trébol", "m"), "heart": ("corazón", "m"), "flower": ("flor", "f"), "flowers": ("flores", "fp"), "leaf": ("hoja", "f"), "charm": ("dije", "m"), "fringe": ("flecos", "mp"), "chain": ("cadena", "f")}[w]
            mods.append(("motif", nm[0], nm[1])); i += 1; continue
        if w == "hoop":
            mods.append(("de", "aro")); i += 1; continue
        if w in ("and",):
            i += 1; continue
        if re.fullmatch(r"\d+k", w):
            karat.append(w.upper()); i += 1; continue
        if re.fullmatch(r"\d+", w) and num is None:
            num = w; i += 1; continue
        if w in ("(", ")", ","):
            i += 1; continue
        unk.append(w); i += 1
    return dict(gems=gems, mods=mods, shapes=shapes, hadj=hadj, unk=unk, num=num, karat=karat)

def gem_phrase(gems, num=None):
    names = []
    for n, g in gems:
        names.append(n)
    # dedupe consecutive duplicates
    out = []
    for n in names:
        if not out or out[-1] != n: out.append(n)
    s = join(out)
    if num: s = num + " " + s
    return s

def render_segment(toks, notes, earrings=False):
    p = parse_np(toks, notes)
    return p

def translate(title):
    key = re.sub(r"\s+", " ", title.lower().strip())
    if key in SPECIAL and SPECIAL[key]: return SPECIAL[key], []
    s = key
    # split parentheses
    paren = ""
    m = re.search(r"\((.*?)\)", s)
    if m:
        inner = m.group(1)
        paren = " (" + {"rose gold": "oro rosa", "white gold": "oro blanco", "yellow gold": "oro amarillo"}.get(inner, inner) + ")"
        s = (s[:m.start()] + s[m.end():]).strip()
    # find type
    allt = lex(s)
    tidx = None
    for k in range(len(allt) - 1, -1, -1):
        if allt[k] in TYPE: tidx = k; break
    if tidx is None: return None, ["notype"]
    ty, tg = TYPE[allt[tidx]]
    earrings = ty in ("Aretes", "Broqueles")
    tail_after = [x for x in allt[tidx+1:] if x not in (",",)]
    post = []
    cut = None
    for k, w in enumerate(tail_after):
        if w in ("with", "in"): cut = k; break
    if cut is not None:
        post = tail_after[cut:]; tail_after = tail_after[:cut]
    body = allt[:tidx] + post
    # split body by with / in
    segs = [[]]; conns = []
    for w in body:
        if w in ("with", "in"):
            conns.append(w); segs.append([])
        else: segs[-1].append(w)
    before = [w for w in segs[0] if w != "and" or True]
    rest = [(conns[k-1], " ".join(segs[k])) for k in range(1, len(segs))]
    p = parse_np(before, [])
    unk = list(p["unk"])
    head_pre = []; head_post = []; des = []; cons = []; tail_ct = []
    for a in p["hadj"]:
        head_pre.append(HEADADJ[a][gi(tg)])
    for sh in p["shapes"]:
        if sh.startswith("en forma"): head_post.append(sh)
        else:
            base = {"redondo": ("redondo", "redonda", "redondos", "redondas"), "oval": ("oval", "oval", "ovales", "ovales"), "marquise": ("marquise",) * 4, "cuadrado": ("cuadrado", "cuadrada", "cuadrados", "cuadradas"), "rectangular": ("rectangular",) * 4}[sh]
            head_pre.append(base[gi(tg)])
    style = []
    mods_post = []
    for m_ in p["mods"]:
        if m_[0] == "style": style.append(m_[1])
        elif m_[0] == "de": des.append(m_[1])
        elif m_[0] == "metal": mods_post.append("en " + m_[1])
        elif m_[0] == "motif": des.append(m_[1])
        elif m_[0] == "mod":
            w = m_[2]
            if w == "solitaire": head_post.append("solitario" if tg != "mp" else "solitario")
            elif w == "drop":
                if earrings: head_post.append("colgantes")
                else: mods_post.append("con gota")
            elif w in ("climber",): head_post.append("trepadores" if tg == "mp" else "trepador")
            elif w == "stud": pass
            elif w == "huggie": head_post.append("huggie")
            elif w in ("bypass", "crossover", "wrap"): head_post.append({"bypass": "cruzado", "crossover": "cruzado", "wrap": "envolvente"}[w] if tg != "f" else {"bypass": "cruzada", "crossover": "cruzada", "wrap": "envolvente"}[w])
            elif w == "cascade": mods_post.append("en cascada")
            elif w == "band": des.append("banda")
            elif w == "link": des.append("eslabones")
            else: mods_post.append(m_[1])
    for x in tail_after:
        if re.fullmatch(r"[\d.]+\s?(ct|g)", x): tail_ct.append(x.replace("ct", " ct").replace("  ", " "))
        elif x not in (",",): unk.append(x)
    gp = gem_phrase(p["gems"], p["num"])
    core = ty
    if head_pre: core += " " + " ".join(head_pre)
    if style: core += " " + " ".join(style)
    dparts = []
    if des: dparts += des
    if gp: dparts.append(gp)
    if dparts: core += " de " + " y ".join(dparts) if len(dparts) < 3 else " de " + join(dparts)
    if head_post: core += " " + " ".join(head_post)
    for x in mods_post: core += " " + x
    if p["karat"] and not mods_post: core += " " + " ".join(p["karat"])
    elif p["karat"]: core += " " + " ".join(p["karat"])
    # rest segments
    for conn, seg in rest:
        st = lex(seg)
        # trailing ct
        cts = [x for x in st if re.fullmatch(r"[\d.]+\s?(ct|g)", x)]
        q_k = [x.upper() for x in st if re.fullmatch(r"\d+k", x)]
        st2 = [x for x in st if x not in cts and not re.fullmatch(r"\d+k", x)]
        # metal?
        txt = None
        if conn == "in":
            mm = " ".join(st2)
            kk = q_k
            txt = "en " + METAL.get(mm, mm) + ((" " + " ".join(kk)) if kk else "")
            if mm not in METAL: unk.append(mm)
        else:
            q = parse_np(st2, [])
            unk += q["unk"]
            bits = []
            g2 = gem_phrase(q["gems"], q["num"])
            pre = []
            post = []
            for a in q["hadj"]: pre.append(a)
            shp = []
            for sh in q["shapes"]:
                if sh.startswith("en forma"): post.append(sh)
                else: shp.append(sh)
            mposts = []; descs = []
            for m_ in q["mods"]:
                if m_[0] == "metal": mposts.append("en " + m_[1])
                elif m_[0] == "de": descs.append(m_[1])
                elif m_[0] == "motif": descs.append(m_[1])
                elif m_[0] == "style": descs.append(m_[1])
                elif m_[0] == "mod":
                    w = m_[2]
                    if w == "solitaire": post.append("solitario")
                    elif w == "drops": descs.append("gotas")
                    elif w == "drop": descs.append("gota")
                    elif w == "cluster": post.append("en racimo")
                    elif w == "section": pass
                    else: mposts.append(m_[1])
            # shapes before gem: "oval solitaire" -> solitario oval ; "pear diamond"
            shp_txt = []
            for sh in shp:
                shp_txt.append(sh)
            body = g2
            if descs and g2: body = " y ".join(descs) + " de " + g2 if descs[0] in ("halo",) else " ".join(descs) + " " + g2
            elif descs: body = " ".join(descs)
            if shp_txt and body:
                # gender agreement of shape with first gem
                g0 = q["gems"][0][1] if q["gems"] else "m"
                fixed = []
                for sh in shp_txt:
                    tbl = {"redondo": ("redondo", "redonda", "redondos", "redondas"), "oval": ("oval", "oval", "ovales", "ovales"), "marquise": ("marquise",) * 4, "cuadrado": ("cuadrado", "cuadrada", "cuadrados", "cuadradas"), "rectangular": ("rectangular",) * 4}
                    fixed.append(tbl[sh][gi(g0)])
                body = body + " " + " ".join(fixed)
            if post: body = (body + " " if body else "") + " ".join(post)
            if mposts: body = (body + " " if body else "") + " ".join(mposts)
            txt = ("con " if conn == "with" else "y ") + body
        core += " " + txt
        tail_ct += cts
    for c in tail_ct: core += " " + c
    core += paren
    core = re.sub(r"\s+", " ", core).strip()
    return core[0].upper() + core[1:], unk

# descriptions
LAB = {"Gold purity": "Pureza del oro", "Piece weight": "Peso de la pieza", "Gold weight": "Peso del oro", "Gold color": "Color del oro", "Size": "Talla", "Diamond": "Diamante",
 "Emerald": "Esmeralda", "Pink sapphire": "Zafiro rosa", "Blue sapphire": "Zafiro azul", "Turquoise": "Turquesa", "Lab-grown diamond": "Diamante de laboratorio", "Ruby": "Rubí",
 "Multicolor sapphire": "Zafiro multicolor", "Aquamarine": "Aguamarina", "Coral": "Coral", "Paraiba Tourmaline": "Turmalina paraíba", "Tanzanite": "Tanzanita",
 "Colombian emerald": "Esmeralda colombiana", "Multicolor gemstone": "Gema multicolor", "Rubellite": "Rubelita", "Mixed tourmaline": "Turmalina mixta", "Opal": "Ópalo",
 "Peridot": "Peridoto", "Yellow diamond": "Diamante amarillo", "Blue topaz": "Topacio azul", "Yellow sapphire": "Zafiro amarillo", "Kunzite": "Kunzita",
 "Orange sapphire": "Zafiro naranja", "Amethyst": "Amatista", "Pearl": "Perla", "Tsavorite": "Tsavorita", "Swiss blue topaz": "Topacio azul suizo"}
VAL = {"Yellow gold": "Oro amarillo", "White gold": "Oro blanco", "Rose gold": "Oro rosa", "Natural Diamonds": "Diamantes naturales", "GIA": "GIA",
 "Delivery in two weeks.": "Entrega en dos semanas.", "Delivery in two weeks": "Entrega en dos semanas"}

def tr_desc(html):
    def lab(m):
        return "<strong>" + LAB.get(m.group(1), m.group(1)) + ":</strong>"
    h = re.sub(r"<strong>(.*?):</strong>", lab, html)
    for en, es in sorted(VAL.items(), key=lambda x: -len(x[0])):
        h = h.replace(">" + en + "<", ">" + es + "<")
        h = h.replace(en, es) if en in h and "<" not in en else h
    h = h.replace("Diamonds ", "Diamantes ").replace("VS clarity", "Claridad VS").replace("Natural Diamonds", "Diamantes naturales")
    h = re.sub(r"(\d+K) yellow gold", r"\1 oro amarillo", h)
    h = re.sub(r"(\d+K) white gold", r"\1 oro blanco", h)
    h = re.sub(r"(\d+K) rose gold", r"\1 oro rosa", h)
    h = re.sub(r"(\d+K) yellow/white gold", r"\1 oro amarillo/blanco", h)
    h = re.sub(r"(\d+K) gold", r"\1 oro", h)
    h = h.replace(" · Sapphire ", " · Zafiro ").replace(" · Emerald ", " · Esmeralda ").replace(" · Turquoise ", " · Turquesa ")
    h = re.sub(r"Size (\d)", r"Talla \1", h)
    h = h.replace("LAB DIAMONDS", "Diamantes de laboratorio")
    return h
