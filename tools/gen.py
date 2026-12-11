# Generates img/phone-<lang>.svg and img/architecture-<lang>.svg (run from img/: python3 ../tools/gen.py)
from xml.sax.saxutils import escape as e
F = 'font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif"'
LOGO = ('<circle cx="24" cy="24" r="22" fill="#8B5CF6"/><path fill="#F4F4F5" fill-rule="evenodd" '
        'd="M24 10.5L35 37h-4.6l-2.3-5.8h-8.2L17.6 37H13zM21.4 27.4h5.2L24 20.6z"/>')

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
