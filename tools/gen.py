# Generates img/phone-<lang>.svg, img/architecture-<lang>.svg and img/way-*-<lang>.svg (run from img/: python3 ../tools/gen.py)
from xml.sax.saxutils import escape as e
F = 'font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif"'
LOGO = ('<rect x="2" y="2" width="44" height="44" rx="12" fill="#8B5CF6"/><path d="M12 21V38.5H36V21" fill="none" stroke="#F4F4F5" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M7 24.7L24 10.2L41 24.7" fill="none" stroke="#F4F4F5" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="24" cy="26.5" r="6.65" fill="none" stroke="#F4F4F5" stroke-width="2.3"/><line x1="24" y1="26.5" x2="24.00" y2="19.85" stroke="#F4F4F5" stroke-width="2" stroke-linecap="round"/><line x1="24" y1="26.5" x2="29.76" y2="23.18" stroke="#F4F4F5" stroke-width="2" stroke-linecap="round"/><line x1="24" y1="26.5" x2="29.76" y2="29.82" stroke="#F4F4F5" stroke-width="2" stroke-linecap="round"/><line x1="24" y1="26.5" x2="24.00" y2="33.15" stroke="#F4F4F5" stroke-width="2" stroke-linecap="round"/><line x1="24" y1="26.5" x2="18.24" y2="29.83" stroke="#F4F4F5" stroke-width="2" stroke-linecap="round"/><line x1="24" y1="26.5" x2="18.24" y2="23.17" stroke="#F4F4F5" stroke-width="2" stroke-linecap="round"/><path fill="#F4F4F5" fill-rule="evenodd" d="M21.3 26.5a2.7 2.7 0 1 0 5.4 0a2.7 2.7 0 1 0-5.4 0zM22.7 26.5a1.3 1.3 0 1 0 2.6 0a1.3 1.3 0 1 0-2.6 0z"/>')

T = {
 "en": dict(
   user1="What's left on the shopping list?",
   tool="Tool: shopping list (shared space)",
   bot1=["Four items: milk, eggs,", "bread and coffee. Lucie added", "the coffee this morning."],
   user2="Remind me Sunday to buy them",
   bot2=["Done: reminder Sunday 10:00.", "I'll also remember you shop", "on Sundays."],
   mem="Saved to memory",
   input="Message", title="Household",
   arch_title="One door in. Everything else stays on your machine.",
   clients="Your devices", android="Android app", web="Web app (planned)", mail="Email",
   server="Your server", gw="Gateway", gw_s=["sign-in (OIDC), profiles,", "routes, per-user scopes"],
   harness="Harness", harness_s=["chat loop, tools,", "extensions"],
   store="Store", store_s=["conversations, files,", "sharing, push"],
   memory="Memory", memory_s=["semantic memory,", "documents"],
   llm="Local model", llm_s=["Ollama, on your GPU"],
   mcp="MCP tools", mcp_s=["yours or the", "community's"],
   idp="Identity provider", idp_s=["Authelia, Keycloak,", "authentik…"],
   cloud="No cloud AI. No telemetry.", only="HTTPS, one public entry point",
 ),
 "fr": dict(
   user1="Qu'est-ce qui reste sur la liste de courses ?",
   tool="Outil : liste de courses (espace partagé)",
   bot1=["Quatre articles : lait, œufs,", "pain et café. Lucie a ajouté", "le café ce matin."],
   user2="Rappelle-moi dimanche de les acheter",
   bot2=["C'est noté : rappel dimanche 10 h.", "Je retiens aussi que vous faites", "les courses le dimanche."],
   mem="Retenu en mémoire",
   input="Message", title="Maison",
   arch_title="Une seule porte d'entrée. Tout le reste reste chez vous.",
   clients="Vos appareils", android="App Android", web="App web (prévue)", mail="E-mail",
   server="Votre serveur", gw="Gateway", gw_s=["connexion (OIDC), profils,", "routes, données par personne"],
   harness="Harness", harness_s=["boucle de chat, outils,", "extensions"],
   store="Store", store_s=["conversations, fichiers,", "partage, notifications"],
   memory="Memory", memory_s=["mémoire sémantique,", "documents"],
   llm="Modèle local", llm_s=["Ollama, sur votre GPU"],
   mcp="Outils MCP", mcp_s=["les vôtres ou ceux", "de la communauté"],
   idp="Fournisseur d'identité", idp_s=["Authelia, Keycloak,", "authentik…"],
   cloud="Aucune IA dans le cloud. Aucune télémétrie.", only="HTTPS, un seul point d'entrée public",
 ),
}

def text(x, y, s, size=13, fill="#F4F4F5", weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" {F} font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{e(s)}</text>'

def lines(x, y, arr, size=13, fill="#F4F4F5", lh=18, anchor="start"):
    return "".join(text(x, y + i * lh, s, size, fill, anchor=anchor) for i, s in enumerate(arr))

def phone(t):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 600" width="300" height="600" role="img" '
         f'aria-label="{e(t["user1"])}">',
         '<rect x="4" y="4" width="292" height="592" rx="40" fill="#0b0b0d" stroke="#3f3f46" stroke-width="2"/>',
         '<rect x="14" y="14" width="272" height="572" rx="31" fill="#121214"/>',
         '<rect x="120" y="24" width="60" height="16" rx="8" fill="#0b0b0d"/>',
         # top bar
         '<g transform="translate(30,58)"><rect width="18" height="2" rx="1" fill="#A1A1AA"/><rect y="6" width="18" height="2" rx="1" fill="#A1A1AA"/><rect y="12" width="12" height="2" rx="1" fill="#A1A1AA"/></g>',
         f'<g transform="translate(135,52) scale(.5)">{LOGO}</g>',
         text(150, 96, t["title"], 11, "#A1A1AA", anchor="middle"),
         '<line x1="14" y1="108" x2="286" y2="108" stroke="#2A2A2E"/>']
    # user bubble 1
    o += ['<rect x="78" y="124" width="196" height="46" rx="16" fill="#2F2A40"/>']
    words = t["user1"]
    split = words.rfind(" ", 0, 26) if len(words) > 26 else len(words)
    o += [lines(90, 143, [words[:split], words[split+1:]] if split < len(words) else [words], 13)]
    # tool chip
    o += ['<rect x="26" y="184" width="236" height="24" rx="12" fill="#1E1E21" stroke="#34343A"/>',
          '<circle cx="40" cy="196" r="4" fill="#8B5CF6"/>', text(50, 200, t["tool"], 10.5, "#A1A1AA")]
    o += [lines(28, 232, t["bot1"], 13.5, "#E4E4E7", 20)]
    # user bubble 2
    o += ['<rect x="70" y="306" width="204" height="44" rx="16" fill="#2F2A40"/>']
    w2 = t["user2"]; s2 = w2.rfind(" ", 0, 26) if len(w2) > 26 else len(w2)
    o += [lines(82, 324, [w2[:s2], w2[s2+1:]] if s2 < len(w2) else [w2], 13)]
    o += [lines(28, 378, t["bot2"], 13.5, "#E4E4E7", 20)]
    o += ['<rect x="26" y="438" width="140" height="24" rx="12" fill="#1E1E21" stroke="#34343A"/>',
          '<path d="M38 450l3 3 6-6" stroke="#86EFAC" stroke-width="1.8" fill="none" stroke-linecap="round"/>',
          text(54, 454, t["mem"], 10.5, "#A1A1AA")]
    # composer
    o += ['<rect x="26" y="524" width="248" height="42" rx="21" fill="#1E1E21" stroke="#34343A"/>',
          text(46, 550, "+", 18, "#A1A1AA"), text(70, 549, t["input"], 13, "#71717A"),
          '<circle cx="252" cy="545" r="14" fill="#F4F4F5"/>',
          '<path d="M252 552v-13M246 545l6-6 6 6" stroke="#121214" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
          '</svg>']
    return "\n".join(o)

def box(x, y, w, h, title, sub, accent=False, dashed=False, fill="#1E1E21"):
    stroke = "#8B5CF6" if accent else "#3F3F46"
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{dash}/>',
         text(x + 16, y + 28, title, 16, "#F4F4F5", 650)]
    s.append(lines(x + 16, y + 50, sub, 12.5, "#A1A1AA", 17))
    return "".join(s)

def arrow(x1, y1, x2, y2, color="#71717A"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.6" marker-end="url(#a)"/>'

def arch(t):
    W, H = 1000, 560
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{e(t["arch_title"])}">',
         '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#A1A1AA"/></marker></defs>',
         f'<rect width="{W}" height="{H}" fill="#161618"/>',
         text(40, 50, t["arch_title"], 20, "#F4F4F5", 650)]
    # clients column
    o += [text(40, 100, t["clients"].upper(), 11.5, "#A1A1AA", 650)]
    for i, (name) in enumerate([t["android"], t["web"], t["mail"]]):
        y = 118 + i * 74
        o += [f'<rect x="40" y="{y}" width="170" height="54" rx="12" fill="#1E1E21" stroke="#3F3F46" stroke-width="1.5"'
              + (' stroke-dasharray="5 4"' if i == 1 else "") + '/>', text(58, y + 33, name, 14.5, "#F4F4F5", 600)]
        o += [arrow(212, y + 27, 300, 228)]
    o += [text(40, 370, t["only"], 12, "#A1A1AA")]
    # server frame
    o += ['<rect x="270" y="80" width="690" height="440" rx="20" fill="none" stroke="#8B5CF6" stroke-width="1.5" stroke-dasharray="7 5"/>',
          '<rect x="292" y="70" width="' + str(len(t["server"]) * 9 + 24) + '" height="22" fill="#161618"/>',
          text(304, 86, t["server"].upper(), 12.5, "#C4B5FD", 700)]
    o += [box(304, 170, 200, 116, t["gw"], t["gw_s"], accent=True)]
    o += [box(580, 108, 170, 92, t["harness"], t["harness_s"])]
    o += [box(580, 222, 170, 92, t["store"], t["store_s"])]
    o += [box(580, 336, 170, 92, t["memory"], t["memory_s"])]
    o += [arrow(506, 210, 576, 156), arrow(506, 228, 576, 268), arrow(506, 246, 576, 380)]
    o += [box(780, 108, 160, 74, t["llm"], t["llm_s"]), box(780, 212, 160, 92, t["mcp"], t["mcp_s"])]
    o += [arrow(752, 142, 776, 142), arrow(752, 172, 776, 244), arrow(665, 202, 665, 220)]
    o += [box(304, 352, 200, 92, t["idp"], t["idp_s"], dashed=True)]
    o += [arrow(404, 350, 404, 290)]
    # no cloud
    o += ['<g transform="translate(790,440)"><rect width="150" height="58" rx="12" fill="#1F1416" stroke="#5A2A30"/>',
          '<path d="M22 37a9 9 0 0 1 2-17 12 12 0 0 1 22 3 7 7 0 0 1-1 14z" fill="none" stroke="#FF5A64" stroke-width="1.6"/>',
          '<line x1="16" y1="44" x2="52" y2="14" stroke="#FF5A64" stroke-width="1.8"/>']
    words = t["cloud"].split(". ")
    o += [lines(62, 25, [w if w.endswith(".") else w + "." for w in words], 10.5, "#FCA5A5", 15)]
    o += ['</g>', '</svg>']
    return "\n".join(o)

for lang, t in T.items():
    open(f"phone-{lang}.svg", "w").write(phone(t))
    open(f"architecture-{lang}.svg", "w").write(arch(t))


# ---- More screens ----
def frame(t_label, body, title, header=True):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 600" width="300" height="600" role="img" '
         f'aria-label="{e(t_label)}">',
         '<rect x="4" y="4" width="292" height="592" rx="40" fill="#0b0b0d" stroke="#3f3f46" stroke-width="2"/>',
         '<rect x="14" y="14" width="272" height="572" rx="31" fill="#121214"/>',
         '<rect x="120" y="24" width="60" height="16" rx="8" fill="#0b0b0d"/>']
    if header:
        o += ['<g transform="translate(30,58)"><rect width="18" height="2" rx="1" fill="#A1A1AA"/><rect y="6" width="18" height="2" rx="1" fill="#A1A1AA"/><rect y="12" width="12" height="2" rx="1" fill="#A1A1AA"/></g>',
              text(150, 70, title, 14, "#F4F4F5", 650, "middle"),
              '<line x1="14" y1="108" x2="286" y2="108" stroke="#2A2A2E"/>']
    o += body + ['</svg>']
    return "\n".join(o)

def composer(ph="Message"):
    return ['<rect x="26" y="524" width="248" height="42" rx="21" fill="#1E1E21" stroke="#34343A"/>',
            text(46, 550, "+", 18, "#A1A1AA"), text(70, 549, ph, 13, "#71717A"),
            '<circle cx="252" cy="545" r="14" fill="#F4F4F5"/>',
            '<path d="M252 552v-13M246 545l6-6 6 6" stroke="#121214" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>']

def avatar(x, y, letter, color, r=12):
    if letter == "A":
        return f'<g transform="translate({x-r},{y-r}) scale({2*r/48})">{LOGO}</g>'
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>' + text(x, y + 4.5, letter, 12, "#121214", 700, "middle")

def other(y, name, color, msg, bot=False):
    """Message from someone else: avatar, name, bubble. Returns (svg, next_y)."""
    h = 14 + 17 * len(msg)
    w = max(len(s) for s in msg) * 6.6 + 22
    fill = "#1E1E21" if not bot else "#221D33"
    stroke = ' stroke="#8B5CF6" stroke-opacity=".55"' if bot else ""
    s = [avatar(36, y + 10, name[0] if not bot else "A", color),
         text(56, y + 6, name, 10.5, color if not bot else "#C4B5FD", 650),
         f'<rect x="54" y="{y+12}" width="{min(w, 222)}" height="{h}" rx="13" fill="{fill}"{stroke}/>',
         lines(65, y + 30, msg, 12.5, "#E4E4E7", 17)]
    return "".join(s), y + 12 + h + 12

def mine(y, msg):
    h = 14 + 17 * len(msg)
    w = max(len(s) for s in msg) * 6.6 + 22
    s = [f'<rect x="{274-w}" y="{y}" width="{w}" height="{h}" rx="13" fill="#2F2A40"/>',
         lines(274 - w + 11, y + 18, msg, 12.5, "#F4F4F5", 17)]
    return "".join(s), y + h + 12

def chip(x, y, label, color="#8B5CF6", w=None):
    w = w or len(label) * 5.6 + 30
    return (f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="12" fill="#1E1E21" stroke="#34343A"/>'
            f'<circle cx="{x+14}" cy="{y+12}" r="4" fill="{color}"/>' + text(x + 24, y + 16, label, 10.5, "#A1A1AA"))

S = {
 "en": dict(
   fam_title="Weekend", fam_sub="Family · 4 people",
   fam=[("Paul", "Picnic at the lake on Saturday?"), ("Lucie", "@airanis what's the weather Saturday?"),
        ("bot", "Sunny, 24 °C after noon.|Good for the lake: bring hats."), ("Tom", "Can we bring the kite?"),
        ("bot", "Wind 15 km/h, perfect for it.|I added it to the shared list.")],
   fam_chip="Shared list: + kite",
   mail_title="Inbox", mail_from="From: Lucie", mail_to="To: assistant@home.example",
   mail_subj="@airanis dinner for 6, no meat", mail_body=["Something quick for Friday,", "with what's in the pantry?"],
   mail_reply="Re: dinner for 6, no meat", mail_rbody=["Chickpea and spinach curry,", "35 min. You have the", "chickpeas and rice; add", "spinach and coconut milk", "to the shopping list?"],
   mail_chip="Answer also in the app", mail_verified="SPF/DKIM verified sender",
   img_user=["Draw a birthday card for Tom:", "a dinosaur with a cake"], img_tool="Tool: images.generate (MCP)",
   img_caption="Happy birthday Tom!", img_save="Save", img_again="Try again", img_title="Birthday",
   as_state="Listening…", as_user=["Set a timer for 12 minutes", "for the pasta"], as_reply=["Timer started:", "12 minutes."],
   as_timer="Pasta", q=("“", "”"), as_hint="Hands-free: speak, it answers aloud", as_title="Assistant",
 ),
 "fr": dict(
   fam_title="Week-end", fam_sub="Famille · 4 personnes",
   fam=[("Paul", "Pique-nique au lac samedi ?"), ("Lucie", "@airanis quel temps samedi ?"),
        ("bot", "Soleil, 24 °C l'après-midi.|Parfait pour le lac : des chapeaux."), ("Tom", "On peut prendre le cerf-volant ?"),
        ("bot", "Vent à 15 km/h, idéal.|Je l'ajoute à la liste partagée.")],
   fam_chip="Liste partagée : + cerf-volant",
   mail_title="Boîte de réception", mail_from="De : Lucie", mail_to="À : assistant@maison.example",
   mail_subj="@airanis dîner pour 6, sans viande", mail_body=["Une idée rapide pour vendredi,", "avec ce qu'il y a au placard ?"],
   mail_reply="Re : dîner pour 6, sans viande", mail_rbody=["Curry de pois chiches et", "épinards, 35 min. Vous avez", "les pois chiches et le riz ;", "j'ajoute épinards et lait de", "coco à la liste de courses ?"],
   mail_chip="Réponse aussi dans l'app", mail_verified="Expéditeur vérifié SPF/DKIM",
   img_user=["Dessine une carte d'anniversaire", "pour Tom : un dinosaure et un gâteau"], img_tool="Outil : images.generer (MCP)",
   img_caption="Joyeux anniversaire Tom !", img_save="Enregistrer", img_again="Refaire", img_title="Anniversaire",
   as_state="J'écoute…", as_user=["Mets un minuteur de 12 minutes", "pour les pâtes"], as_reply=["Minuteur lancé :", "12 minutes."],
   as_timer="Pâtes", q=("« ", " »"), as_hint="Mains libres : parlez, il répond à voix haute", as_title="Assistant",
 ),
}
COLORS = {"Paul": "#7DD3FC", "Lucie": "#F9A8D4", "Tom": "#FDE68A"}

def family(s):
    b = [text(150, 90, s["fam_sub"], 10.5, "#A1A1AA", anchor="middle")]
    for i, (n, c) in enumerate([("P", "#7DD3FC"), ("L", "#F9A8D4"), ("T", "#FDE68A"), ("V", "#86EFAC")]):
        b.append(avatar(224 + i * 14, 64, n, c, 9))
    y = 122
    for who, msg in s["fam"]:
        parts = msg.split("|") if "|" in msg else [msg]
        if who == "Lucie":
            frag, y = mine(y, [msg[:len(msg)] ] if len(msg) < 30 else [msg[:msg.rfind(' ',0,30)], msg[msg.rfind(' ',0,30)+1:]])
        elif who == "bot":
            frag, y = other(y, "Airanis", "#8B5CF6", parts, bot=True)
        else:
            m = [msg] if len(msg) < 30 else [msg[:msg.rfind(' ',0,30)], msg[msg.rfind(' ',0,30)+1:]]
            frag, y = other(y, who, COLORS[who], m)
        b.append(frag)
    b.append(chip(54, y - 2, s["fam_chip"], "#86EFAC"))
    return frame(s["fam_sub"], b + composer(), s["fam_title"])

def email(s):
    b = ['<path d="M266 64l-8 0M258 64l4-4M258 64l4 4" stroke="#A1A1AA" stroke-width="1.6" fill="none"/>']
    # incoming mail
    b += ['<rect x="26" y="122" width="248" height="132" rx="14" fill="#1E1E21" stroke="#34343A"/>',
          avatar(46, 144, "L", "#F9A8D4", 11), text(64, 141, s["mail_from"], 11.5, "#F4F4F5", 650),
          text(64, 156, s["mail_to"], 10, "#A1A1AA"),
          text(40, 182, s["mail_subj"], 12.5, "#C4B5FD", 650),
          lines(40, 204, s["mail_body"], 12, "#D4D4D8", 17),
          '<path d="M232 141l3 3 6-6" stroke="#86EFAC" stroke-width="1.6" fill="none"/>',
          text(40, 244, s["mail_verified"], 9.5, "#86EFAC")]
    # reply
    b += ['<rect x="26" y="268" width="248" height="172" rx="14" fill="#221D33" stroke="#8B5CF6" stroke-opacity=".55"/>',
          avatar(46, 290, "A", "#8B5CF6", 11), text(64, 287, "Airanis", 11.5, "#C4B5FD", 650),
          text(64, 302, s["mail_reply"], 10, "#A1A1AA"),
          lines(40, 330, s["mail_rbody"], 12.5, "#E4E4E7", 19)]
    b.append(chip(26, 456, s["mail_chip"], "#8B5CF6"))
    return frame(s["mail_subj"], b, s["mail_title"])

def image(s):
    y = 122
    frag, y = mine(y, s["img_user"]); b = [frag]
    b.append(chip(26, y, s["img_tool"], "#8B5CF6")); y += 36
    # picture
    b += ['<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FDE68A"/><stop offset="1" stop-color="#FDBA74"/></linearGradient></defs>',
          f'<rect x="26" y="{y}" width="248" height="232" rx="14" fill="url(#sky)"/>',
          f'<g transform="translate(26,{y})">',
          '<circle cx="40" cy="36" r="5" fill="#F472B6"/><circle cx="210" cy="30" r="4" fill="#60A5FA"/><circle cx="190" cy="70" r="3" fill="#A78BFA"/><circle cx="60" cy="80" r="3" fill="#34D399"/>',
          '<rect x="0" y="188" width="248" height="44" fill="#86C77A"/>',
          # dinosaur
          '<path d="M40 190 C40 150 70 128 104 132 C120 134 128 120 126 104 C124 90 136 80 150 84 C166 88 168 104 160 114 C150 126 146 140 150 160 C154 180 150 190 140 190 Z" fill="#4ADE80" stroke="#166534" stroke-width="2"/>',
          '<path d="M40 190 C24 186 12 176 8 166 C22 172 34 174 44 172" fill="#4ADE80" stroke="#166534" stroke-width="2"/>',
          '<circle cx="146" cy="96" r="3.2" fill="#14532D"/>',
          '<path d="M150 108 q6 4 12 0" stroke="#14532D" stroke-width="2" fill="none" stroke-linecap="round"/>',
          '<path d="M80 136 l6 -12 l6 12 M96 134 l6 -12 l6 12 M112 134 l5 -11 l5 11" fill="#22C55E" stroke="#166534" stroke-width="1.5"/>',
          '<rect x="70" y="182" width="12" height="16" rx="3" fill="#4ADE80" stroke="#166534" stroke-width="2"/><rect x="118" y="182" width="12" height="16" rx="3" fill="#4ADE80" stroke="#166534" stroke-width="2"/>',
          # cake
          '<rect x="168" y="150" width="58" height="40" rx="5" fill="#F9A8D4" stroke="#9D174D" stroke-width="2"/>',
          '<path d="M168 162 q7 8 14 0 q7 8 15 0 q7 8 14 0 q7 8 15 0" stroke="#FFF" stroke-width="3" fill="none"/>',
          '<rect x="184" y="134" width="4" height="16" fill="#60A5FA"/><rect x="196" y="134" width="4" height="16" fill="#F472B6"/><rect x="208" y="134" width="4" height="16" fill="#34D399"/>',
          '<path d="M186 128 q3 4 0 6 q-3 -2 0 -6M198 128 q3 4 0 6 q-3 -2 0 -6M210 128 q3 4 0 6 q-3 -2 0 -6" fill="#F97316"/>',
          text(124, 222, s["img_caption"], 15, "#14532D", 800, "middle"),
          '</g>']
    y += 246
    b += [f'<rect x="26" y="{y}" width="{len(s["img_save"])*7+30}" height="28" rx="14" fill="#F4F4F5"/>',
          text(41, y + 18.5, s["img_save"], 11.5, "#121214", 650),
          f'<rect x="{26+len(s["img_save"])*7+40}" y="{y}" width="{len(s["img_again"])*7+30}" height="28" rx="14" fill="none" stroke="#3F3F46"/>',
          text(26 + len(s["img_save"]) * 7 + 55, y + 18.5, s["img_again"], 11.5, "#F4F4F5", 600)]
    return frame(" ".join(s["img_user"]), b + composer(), s["img_title"])

def assistant(s):
    b = ['<defs><radialGradient id="orb" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#C4B5FD"/><stop offset=".55" stop-color="#8B5CF6"/><stop offset="1" stop-color="#4C1D95"/></radialGradient></defs>',
         text(150, 72, s["as_title"], 14, "#F4F4F5", 650, "middle"),
         '<circle cx="150" cy="188" r="92" fill="#8B5CF6" opacity=".08"/>',
         '<circle cx="150" cy="188" r="74" fill="#8B5CF6" opacity=".14"/>',
         '<circle cx="150" cy="188" r="56" fill="url(#orb)"/>']
    for i, h in enumerate([10, 22, 34, 22, 14, 28, 18]):
        x = 126 + i * 8
        b.append(f'<rect x="{x}" y="{188-h/2}" width="4" height="{h}" rx="2" fill="#F4F4F5" opacity=".9"/>')
    b += [text(150, 298, s["as_state"], 12, "#C4B5FD", 600, "middle"),
          lines(150, 328, [s["q"][0] + s["as_user"][0], s["as_user"][1] + s["q"][1]], 15, "#F4F4F5", 21, "middle"),
          lines(150, 384, s["as_reply"], 13, "#A1A1AA", 18, "middle"),
          # timer card
          '<rect x="60" y="414" width="180" height="62" rx="16" fill="#1E1E21" stroke="#34343A"/>',
          '<circle cx="88" cy="445" r="14" fill="none" stroke="#34343A" stroke-width="3"/>',
          '<path d="M88 431 A14 14 0 1 1 74.5 448" fill="none" stroke="#8B5CF6" stroke-width="3" stroke-linecap="round"/>',
          text(112, 441, s["as_timer"], 11, "#A1A1AA"), text(112, 461, "11:58", 20, "#F4F4F5", 700),
          # buttons
          '<circle cx="106" cy="530" r="22" fill="#1E1E21" stroke="#34343A"/>',
          '<path d="M98 522l16 16M114 522l-16 16" stroke="#A1A1AA" stroke-width="2" stroke-linecap="round"/>',
          '<circle cx="194" cy="530" r="22" fill="#F4F4F5"/>',
          '<rect x="189" y="518" width="10" height="16" rx="5" fill="#121214"/>',
          '<path d="M184 528a10 10 0 0 0 20 0M194 538v6" stroke="#121214" stroke-width="2" fill="none" stroke-linecap="round"/>',
          text(150, 574, s["as_hint"], 9.5, "#71717A", anchor="middle")]
    return frame(" ".join(s["as_user"]), b, s["as_title"], header=False)

if __name__ == "__main__":
    for lang, s in S.items():
        for name, fn in (("family", family), ("email", email), ("image", image), ("assistant", assistant)):
            open(f"{name}-{lang}.svg", "w").write(fn(s))


# The three ways to run Airanis, and the shared relay that is only an idea (section "ways" of the home page)
W = {
 "en": dict(
   home="YOUR HOME", phone="YOUR PHONE", device="YOUR DEVICE", app="App", server="Your server", server_s=["large model,", "memory, tools"],
   small="Small model", small_s=["on the phone"], data="Chats, memory", data_s=["on the phone"],
   none="Nothing goes to an AI provider", anon="masked", api="AI provider", api_s=["large model,", "your key"], out="Your request leaves, masked first",
   you="You", other="Someone", relay="Shared relay", relay_s=["mixes everyone's", "requests"], papi_s=["sees the pool,", "not the person"], idea="IDEA, NOT BUILT YET",
   l_home="Self-hosted: the app talks to your own server at home, which runs the model, the memory and the tools. Nothing goes to an AI provider.",
   l_phone="On the phone: the app, a small model, the chats and the memory are all inside the phone. Nothing goes to an AI provider.",
   l_api="Third-party API: chats and memory stay on your device; each request is masked, then sent to the AI provider with your key.",
   l_relay="Idea, not built yet: requests from many people go through a shared relay, and the AI provider sees the pool, not the person."),
 "fr": dict(
   home="CHEZ VOUS", phone="VOTRE TÉLÉPHONE", device="VOTRE APPAREIL", app="App", server="Votre serveur", server_s=["grand modèle,", "mémoire, outils"],
   small="Petit modèle", small_s=["sur le téléphone"], data="Chats, mémoire", data_s=["sur le téléphone"],
   none="Rien ne part vers un fournisseur d'IA", anon="masqué", api="Service d'IA", api_s=["grand modèle,", "votre clé"], out="La demande part, masquée d'abord",
   you="Vous", other="Quelqu'un", relay="Relais commun", relay_s=["mélange les", "demandes de tous"], papi_s=["voit le groupe,", "pas la personne"], idea="IDÉE, PAS ENCORE CONSTRUITE",
   l_home="Auto-hébergé : l'app parle à votre serveur, chez vous, qui fait tourner le modèle, la mémoire et les outils. Rien ne part vers un fournisseur d'IA.",
   l_phone="Sur le téléphone : l'app, un petit modèle, les conversations et la mémoire sont tous dans le téléphone. Rien ne part vers un fournisseur d'IA.",
   l_api="API tierce : conversations et mémoire restent sur votre appareil ; chaque demande est masquée, puis envoyée au fournisseur d'IA avec votre clé.",
   l_relay="Idée, pas encore construite : les demandes de nombreuses personnes passent par un relais commun, et le fournisseur d'IA voit le groupe, pas la personne."),
}
VIOLET, AMBER, GREEN = "#8B5CF6", "#F5B84B", "#86EFAC"

def way(label, body, w=340, h=210):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{e(label)}">'
            '<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#A1A1AA"/></marker></defs>'
            f'<rect width="{w}" height="{h}" rx="12" fill="#161618"/>' + "".join(body) + '</svg>')

def zone(x, y, w, h, title, color=VIOLET):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="none" stroke="{color}" stroke-width="1.5" stroke-dasharray="7 5"/>'
            + text(x + 14, y + 22, title, 11, "#C4B5FD" if color == VIOLET else color, 700))

def node(x, y, w, h, title, sub=(), stroke="#3F3F46"):
    top = y + h / 2 + 5 - 8 * len(sub)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#1E1E21" stroke="{stroke}" stroke-width="1.5"/>'
            + text(x + w / 2, top, title, 13, weight=650, anchor="middle")
            + lines(x + w / 2, top + 18, sub, 12, "#A1A1AA", lh=16, anchor="middle"))

def ways(t):
    foot = lambda s, c: text(170, 194, s, 12.5, c, 600, "middle")
    yield "home", way(t["l_home"], [zone(14, 14, 312, 156, t["home"]),
        node(30, 66, 84, 64, t["app"]), arrow(116, 98, 166, 98),
        node(170, 52, 140, 92, t["server"], t["server_s"], VIOLET), foot(t["none"], GREEN)])
    yield "phone", way(t["l_phone"], [zone(14, 14, 312, 156, t["phone"]),
        node(30, 66, 84, 64, t["app"]), arrow(116, 90, 166, 74), arrow(116, 106, 166, 128),
        node(170, 40, 140, 56, t["small"], t["small_s"], VIOLET), node(170, 104, 140, 56, t["data"], t["data_s"]), foot(t["none"], GREEN)])
    yield "api", way(t["l_api"], [zone(14, 14, 146, 156, t["device"]),
        node(28, 44, 118, 46, t["app"]), node(28, 106, 118, 52, t["data"]),
        arrow(148, 67, 206, 92), text(194, 43, t["anon"], 12, "#C4B5FD", 600, "middle"),
        node(210, 52, 118, 92, t["api"], t["api_s"], AMBER), foot(t["out"], AMBER)])
    people = [t["other"], t["you"], t["other"]]
    yield "relay", way(t["l_relay"], [zone(10, 10, 440, 210, t["idea"], AMBER)]
        + [node(24, 48 + i * 54, 92, 42, p, stroke=VIOLET if i == 1 else "#3F3F46") for i, p in enumerate(people)]
        + [arrow(118, 69 + i * 54, 158, 113 + i * 10) for i in range(3)]
        + [node(162, 77, 128, 92, t["relay"], t["relay_s"], AMBER), arrow(292, 123, 316, 123),
           node(320, 77, 118, 92, t["api"], t["papi_s"])], 460, 230)

for lang, t in W.items():
    for name, svg in ways(t):
        open(f"way-{name}-{lang}.svg", "w").write(svg)
