# -*- coding: utf-8 -*-
# Genera il .md sorgente dal contenuto condiviso e ci aggiunge le note fact-check,
# che restano solo qui: sono per Alberto e il caporedattore, non vanno nel docx/pdf.
import os
import sys

HERE = os.path.dirname(__file__)
sys.path.insert(0, HERE)
import content as c

OUT = os.path.join(HERE, "recensione-eurobet-2026.md")

FACT_CHECK = """## Note interne (non vanno nel docx/pdf)

Versione del 02/12/2026, metodo prova sul campo sul modello MyLotteries. Fonti e decisioni di Alberto in `prova-sul-campo-2026-12.md`.

- **Fonti**: eurobet.it raggiungibile il 02/12/2026 (home dietro Cloudflare, pagine guida e promo leggibili): bonus nuovi iscritti, guide depositi e prelievi, contatti, Chi siamo, termini del conto, gioco responsabile. Pagine Combo Builder, ReadyBet e Priority Club caricate in JavaScript: contenuto non letto, descrizioni ridotte al minimo.
- **Decisioni di Alberto**: voto 4/5; struttura Sisal/MyLotteries; comparativa senza bonus e senza voti app affiancati; giudizio sui conti chiusi a chi abusa dei bonus girato in positivo, una volta, come esperienza di settore; voce 12 proposta da Claude su fatti T&C e confermata.
- **Check del 02/12/2026**: Astra non usato (scelta di Alberto, "check interno no Astra"), sostituito da tre revisori locali, Claude come chi ha scritto: revisore-astra 6,5/10 (eurobet.it in 403 al suo WebFetch, T&C non riletti da lui), revisore-codex 6/10, revisore di bozze, SEO e GEO. Applicati: ripetizioni tagliate, "senza spese salvo il bollettino", voto app dichiarato sui rating dello store, titolo senza APP, box del settore senza chiusa a effetto e in seconda persona, H2 con Eurobet, frasi GEO nelle FAQ, tetto dei 100€ attribuito ai T&C, limiti e autoesclusione come obblighi di sistema. Non applicati: Coral 1999 (la pagina Chi siamo ufficiale dice 1998), emoji nel box voto (formato della serie), Combo Builder (esiste la pagina ufficiale e l'ha usato Alberto), Classici 4,7 (4,65 arrotondato).
- **SEO proposti**: meta title "Recensione Eurobet 2026: prova del conto, bonus e prelievi"; meta description "Recensione Eurobet 2026: prova diretta del conto con concessione ADM, WelCOMBOnus, prelievo PayPal in qualche ora, assistenza e voto finale 4 su 5."
- **Da rimisurare il giorno dell'invio**: rating App Store, bonus.
"""


def bullet(text):
    return f"- {text}"


lines = [f"# {c.HEADER.replace('  ', ' ')}", "", f"**{c.TITLE}**", c.SUBTITLE, ""] + ([c.CTA, ""] if c.CTA else []) + ["---", ""]
stars, t2, s2, t3, s3 = c.RATING
lines += [f"{stars} | {t2}: {s2} | {t3}: {s3}", ""]

for block in c.BLOCKS:
    kind, args = block[0], block[1:]
    if kind == "h1":
        lines += [f"## {args[0]}", ""]
    elif kind == "h2":
        lines += [f"### {args[0]}", ""]
    elif kind in ("body", "small"):
        lines += [args[0], ""]
    elif kind == "info":
        lines += ["| Campo | Dettaglio |", "|---|---|"] + [f"| {k} | {v} |" for k, v in args[0]] + [""]
    elif kind == "callout":
        lines += [f"### {args[0]}", ""] + [bullet(x) for x in args[1]] + [""]
    elif kind == "table":
        headers, rows = args[0], args[1]
        lines += ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
        lines += ["| " + " | ".join(r) + " |" for r in rows] + [""]
    elif kind == "avg":
        lines += [f"**{args[0]}**", ""]
    elif kind == "note":
        lines += [f"**{args[0]}**: {args[1]}", ""]
    elif kind == "final":
        lines += [f"## {args[0]}", ""]
    elif kind == "divider":
        lines += ["---", ""]

lines += [c.FOOTER, "", "---", "", FACT_CHECK]

with open(OUT, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("Salvato:", OUT)
