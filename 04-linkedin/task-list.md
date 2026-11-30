# Piano Editoriale LinkedIn — produzione

> **Stato al 19/11/2026:** il calendario attivo è il **Blocco 8** (24/11-22/12, newsletter N11-N14 e quattro post) in `piano-editoriale-2026.md`. Le scadenze stanno nel foglio "Registro task", progetto Contenuti LinkedIn (Linear non si usa più dal 10/11). Tutto ciò che segue è storico fino al Blocco 7: dove nomina Linear, vale il registro.
>
> **Questo file è il piano, non il registro.** Dal 01/09/2026 le scadenze operative vivono su Linear, progetto **Contenuti LinkedIn**. Qui restano il ragionamento, gli slittamenti motivati, il backlog e lo storico: cose che Linear non regge e che servono comunque.
>
> **La due date su Linear è la colonna "Creare entro", non "Pubblica".** La data di pubblicazione sta nel titolo della issue, formato `[pubb. GG/MM]`. Convenzioni complete: `../automations/linear-convenzioni.md`.
>
> Se il piano cambia: aggiorna prima `piano-editoriale-2026.md`, poi questo file, poi lancia `/agenda` per riallineare Linear.
>
> ⚠️ **Numerazione newsletter:** questo file elenca ancora la sequenza pre-01/09. La sequenza valida è in `piano-editoriale-2026.md`, aggiornata dopo la Lezione 10 MLR: N4 (04/09) · **N5 checklist compliance (11/09, nuova)** · N6 esports (18/09, era N5) · N7 aggregator multi-mercato (25/09, nuova) · N8 Europa (02/10, era N6). La newsletter passa a **settimanale dall'11/09**.
>
> Aggiornato: 2026-07-14 — allineata a `piano-editoriale-2026.md` (ritmo ridotto esteso a tutta l'estate, deciso il 13/07: 2 post/settimana + newsletter bisettimanale piena — aggiunta edizione N3 intermedia, N4-N6 rinumerate; settembre a pieno regime solo dopo checkpoint analytics) + regola ferie: **14-22/07 Alberto attivo solo su Softswiss, nessuna attività LinkedIn**.
> **Slittamento 2 settimane (14/07):** il sondaggio IT di apertura Blocco 1 non è uscito il 13-14/07 — lezione MLR del 13/07 saltata, Alberto vuole il parere di MLR prima di pubblicare (atteso entro lezione 7 MLR, prevista per il 27/07). Pubblicandolo lunedì 27/07, tutto il calendario da Blocco 2 in poi (post e newsletter) slitta di 2 settimane esatte per non mischiare blocchi IT/EN — dettaglio in `piano-editoriale-2026.md`, sezione "Ritmo ridotto".
> Le date sono verificate sull'ancora 01/07/2026 = mercoledì.
> **Settimana di recupero (07/08/2026):** i tre pezzi di Blocco 2 previsti per il 05/08 e il 07/08 non sono stati prodotti. Recuperati negli slot della settimana 10-14/08 — post Tony Bloom Lun 10/08, carosello Portfolio giochi Mer 12/08, newsletter N2 Ven 14/08 insieme al carosello Claude che chiude il blocco. **Il resto del calendario non si muove:** Blocco 3 apre regolarmente Lun 17/08, Blocco 4-6 e il checkpoint analytics di fine agosto restano dove sono. Resta da decidere la cadenza di N3 (vedi punto 9 in "Prossimi task").
> **Aggiornamento 01/08/2026 (post Lezione 8 MLR):** aggiunto il carosello Mer 05/08 "Portfolio giochi" (framework PAS, unica eccezione al ritmo ridotto in Blocco 2) e corretta un'incongruenza — la grafica AI nel BDM di Mer 12/08 era rimasta attiva per errore, ora in backlog. Dettaglio completo in `piano-editoriale-2026.md`.
> **Slittamento weekend (11/09/2026):** carosello EN + newsletter N5 IT di chiusura Blocco 4, previsti Ven 11/09, non sviluppati in tempo — pubblicarli avrebbe significato uscire sabato 12/09, contro la regola oraria B2B. Spostati a Lun 14/09. Il post di apertura Blocco 5 (Esports, già Lun 14/09) slitta al mercoledì 16/09, eccezione una tantum al taglio del mercoledì (stesso trattamento del 12/08). Nessuno slittamento a valle. Dettaglio in `piano-editoriale-2026.md`.

Ogni riga è un task di produzione. Colonna "Grafica" sempre esplicita.
Prima di segnare "Pubblicato", passare il contenuto dalla checklist `content-strategy/analisi-post-pre-pubblicazione.md`.

**Regola "creare entro":** contenuto di lunedì → creare entro il giovedì della settimana precedente; contenuto di mercoledì → creare entro il lunedì stesso; contenuto di venerdì → creare entro il mercoledì stesso.

**Regola grafiche (12/07):** mai Alberto da solo — Claude prepara prompt/brief, guida passo passo e compone. Standard corrente in `content-strategy/grafiche-workflow.md` (main image: Gemini + composizione HTML; infografiche/caroselli: Canva/NotebookLM). Si producono solo a testo approvato; l'export finale si salva in `grafiche/`.

**Regola remind (riscritta il 01/09/2026):** una riga con una scadenza diventa una issue Linear nel progetto Contenuti LinkedIn, e da lì la raccoglie ALDO nel brief delle 08:30. Basta questo.

Non si schedulano più DM Slack singoli per le scadenze puntuali: era la regola del 12/07, ed è la stessa che il 17/07 ha fatto arrivare "Domani pubblichi: Post AGCOM" per uno slot spostato di due settimane. Un messaggio fissato a una data non si aggiorna quando il piano si riflowa, mentre ALDO rilegge Linear a ogni run. Se in coda restano vecchi promemoria schedulati, si cancellano a mano da Slack (icona fulmine → Scheduled messages).

---

## Ricorrenze

> **Dal 10/11/2026 le cadenze vere stanno nella scheda "Ricorrenze" del foglio "Registro task"**, e le crea ogni lunedì `scegliOggi` (Apps Script). ALDO è spento e Linear non si usa più: dove il testo sotto nomina ALDO o Linear è storico. Questa tabella resta come piano: se una cadenza cambia, si cambia **prima la riga nella scheda** e poi questa. Regole in `automations/oggi-regole.md`.

> **Sezione letta da ALDO ogni lunedì mattina.** Per ogni riga sotto, se la ricorrenza cade nella settimana corrente e non esiste già una issue aperta con quel titolo e quella data, ALDO la crea su Linear (progetto **Contenuti LinkedIn**, label `ricorrente` + `admin`).
>
> **Formato vincolante:** stesse colonne delle altre task list. Le cadenze stanno solo qui, mai dentro un prompt di agente.

| Titolo issue | Cadenza | Giorno | Cosa controllare |
| --- | --- | --- | --- |
| Revisione settimanale LinkedIn | settimanale | lunedì | Lanciare `/linkedin-settimana`. Quindici minuti: metriche lifetime, archivio, confronto bozze/pubblicato. Se la settimana salta, salta: la successiva copre anche quella |

Aggiunta il 25/09/2026 (piano `../plans/2026-09-25-linkedin-archivio-metriche-apprendimento-bozze.md`). Una sola ricorrenza di proposito: è il pezzo che fa imparare le skill, e un rito che si somma ad altri riti viene abbandonato. Se il tempo effettivo supera i quindici minuti si taglia (prima la fonte B, poi lo scroll), non si allarga.

---

## Fuori piano — reattivo a stimoli del momento

| Data | Formato | Lingua | Contenuto | Stato |
|---|---|---|---|---|
| 21/07 | Post evento sponsorizzato | EN | Tech Race Summit 2026 (evento SOFTSWISS, 10/09 Varsavia) — recuperato a posteriori dall'export analytics del 14/08, non passato dal processo editoriale standard | [x] Pubblicato — `post-2026-07-21-tech-race-summit.md` |
| 11/08 | Repost + commentario | EN | Licensing come vero collo di bottiglia dello scaling multi-mercato — reattivo alla menzione Jamma (panel SOFTSWISS 27/08) | [x] Pubblicato — `post-2026-08-11-scaling-regulated-markets.md` |
| 18/08 | Post testo | IT | Morte di Varenne — omaggio + angolo mercato (declino del verticale ippica nelle scommesse) | [x] Pubblicato — `post-2026-08-18-varenne-morte.md` — grafiche (main image Gemini, infografica NotebookLM) in produzione |
| 21/08 | Commento sotto post Jamma | IT | Terzo touchpoint Tech Race Summit 2026 — Alberto taggato nel post Jamma su Stake/Servers.com/Pragmatic Play partner, insieme a Fabio Kas, Sergey Kastukevich, Hub88, TrueLabel, The Playa, EvenBet Gaming, BGaming | [x] Testo confermato da Alberto — pubblicazione diretta (commento, non richiede file dedicato) |
| 22/08 | Post testo | EN | Morte di Paul Gauselmann, fondatore Merkur Group — omaggio + lettura del metodo (pazienza prima del prodotto, legittimità costruita insieme al settore) | [x] Pubblicato — `post-2026-08-22-paul-gauselmann.md` |
| 31/08 | Post con immagine | IT | Caso "True Data" Serie A — mancanza di coordinamento tra Lega Serie A, ADM e AGCOM, angolo ACCA agganciato al precedente "spazi quote" (AGCOM 132/19/CONS) | [~] Testo confermato — `post-2026-08-31-true-data-serie-a.md`. Main image Gemini+HTML in produzione, in attesa del file in `grafiche/inbox/` |
| 02/09 | Post testo | IT | Fusione Lottomatica-CIRSA — newsjacking, angolo mercato aggregator/provider IT (non solo lettura finanziaria del deal) | [x] **Pubblicato il 02/09** (confermato da Alberto il 03/09) — `post-2026-09-02-lottomatica-cirsa-merger.md`. Nessuna grafica. Ripreso in LinkedIn Notizie il 03/09 |
| 08/09 | Post testo | IT | Inter senza sponsor sulla maglia contro il Real Madrid (Champions) — newsjacking, angolo: il decreto dignità è più severo della norma spagnola, non il contrario come raccontato dalla stampa | [x] **Pubblicato l'08/09** (confermato da Alberto) — `post-2026-09-08-inter-decreto-dignita.md`. Nessuna grafica |
| 28/09 | Post con due infografiche | EN | Brasile, MP 1.394: divieto delle scommesse a quota fissa. Angolo: la licenza non dice per quanto tempo puoi operare (seguito del post del 25/09) | [x] **Pubblicato il 28/09** (confermato da Alberto) — `post-2026-09-28-brazil-ban-licence-how-long.md`, con le due infografiche. Testo rivisto dopo il fact-check esterno del 28/09. Il post GGL (ALB-128) è rimasto il 28/09 alle 11:00, due ore e mezza prima: il 29/09 è occupato da un post richiesto da Softswiss |
| 06/10 | Post con immagine | EN | Brasile, sponsor di maglia: dieci giorni per togliere gli sponsor delle scommesse. Angolo: la durata della transizione decide se un divieto è politica o shock (Italia fino a un anno, Belgio cinque anni, Brasile dieci giorni). Nato dal video del 30/09 | [x] **Pubblicato/programmato per il 06/10** (confermato da Alberto il 04/10) — `post-2026-10-06-brazil-sponsorship-ban-ten-days.md` + `grafiche/2026-10-06-brazil-sponsorship-ban-ten-days-cover.png`. Testo rivisto dopo Codex high il 03/10 |
| 20/09 | Post con immagine | IT | Partecipazione (pubblico) a SiGMA World Roma 2026, presentazione ufficiale in Campidoglio — Open Mic Vision 2030, angolo: dalle parole ai fatti, chi mette insieme il puzzle tra attori diversi, agganciato al lavoro di Game Aggregator | [~] Testo confermato — `post-2026-09-20-gioco-legale-2030.md`. Foto di gruppo già disponibile, nessuna grafica da produrre. Da pubblicare: oggi è domenica, prossimo slot B2B utile martedì 22/09 |
| 28/10 | Repost + introduzione | EN | Live Panel Softswiss "2027 iGaming Trends: Turning Insights into Action" (report con WorldGaming). Due righe sulla domanda dei bonus, Alberto spettatore | [x] **Pubblicato il 28/10** (confermato da Alberto) — `post-2026-10-28-repost-live-panel-trends-2027.md`. Check dei revisori Claude, Astra non disponibile |
| 30/11 | Post testo + foto | IT | Milan Games Week, secondo panel di John Romero e la gamification del casinò online: un percorso con una fine conviene all'operatore; accompagna la newsletter Jamma del 30/11 | [x] Pubblicato (confermato da Alberto il 30/11) — `post-2026-11-30-milan-games-week-romero.md` — foto dal telefono di Alberto, check locale tre revisori |

---

## Pubblicato (storico)

| Pubblica | Giorno | Formato | Lingua | Contenuto | Stato |
|---|---|---|---|---|---|
| 01/07 | Mer | Sondaggio | EN | Retail vs online: dove scommetti? | [x] Pubblicato (case study Lezione 6 — 0 voti) |
| 03/07 | Ven | Grafica | EN | Dati maggio: narrativa del declino ribaltata | [x] Pubblicato |
| 06/07 | Lun | Post testo | EN | La ricevitoria come luogo di socialità | [x] Pubblicato |
| 07/07 | Mar | Post testo | EN | 350 skin sparite, 46 operatori rimasti | [x] Pubblicato — `post-2026-07-07-consolidamento-mercato-adm.md` |
| 09/07 | Gio | Grafica | IT | Infografica riordino ADM — prima/dopo | [x] Pubblicato — `post-2026-07-09-infografica-riordino-adm.md` (Canva) |
| 10/07 | Ven | Carosello | IT | 5 operatori ADM che crescono nel 2026 | [x] Pubblicato — `carosello-2026-07-10-operatori-adm-crescita.md` |
| 10/07 | Ven | **Newsletter N1 — The Betting Edge** | IT | Riordino licenze ADM — approfondimento | [x] Pubblicato — `newsletter-2026-07-10-n1-riordino-adm.md` |

---

## Ritmo ridotto — luglio, agosto e settembre (13/07 – 11/09)

**Ritmo ridotto esteso** (deciso 10/07, confermato ed esteso il 13/07, slittato 2 settimane il 14/07): 2 post/settimana per tutto il periodo, mercoledì (grafica) sempre saltato. Newsletter bisettimanale piena, senza salti: aggiunta un'edizione intermedia N3, di conseguenza N4/N5/N6 rinumerate (vedi righe sotto). Le grafiche saltate vanno in backlog (sotto).
**Ferie 14-22/07**: nessuna attività LinkedIn. Il sondaggio IT non è uscito prima della ferie — pubblica dopo, il 27/07 (vedi nota slittamento in alto).

| Pubblica | Giorno | Formato | Lingua | Contenuto | Grafica | Creare entro | Stato |
|---|---|---|---|---|---|---|---|
| ~~13/07~~ → ~~27/07~~ | ~~Lun~~ | Sondaggio | IT | Perché i giocatori esperti scelgono i siti non regolamentati? | No | Fatto | [x] **Non si pubblica** — deciso da Alberto (02/08). Testo resta pronto in caso di riuso futuro, ma Blocco 1 IT chiude senza questo pezzo |
| ~~17/07~~ → ~~31/07~~ | ~~Ven~~ | Post testo | IT | Il paradosso AGCOM 85/26/CONS (Atto 3) | No | Già scritto | [x] **Non si pubblica** — deciso da Alberto (02/08). Testo resta salvato in `post-2026-07-17-paradosso-agcom.md` in caso di riuso futuro, ma Blocco 1 IT chiude senza questo pezzo |
| ~~20/07~~ → **03/08** | ~~Lun~~ Lun | Sondaggio | EN | In betting, who really creates value? | No | 30/07 (Gio) | [x] Pubblicato — schedulato su LinkedIn nativo per lunedì 03/08 ore 10:30 — `sondaggio-2026-08-03-chi-crea-valore.md` |
| ~~07/08~~ → **10/08** | ~~Ven~~ Lun | Post testo | EN | Tony Bloom non scommette: la distinzione che cambia tutto | No | **subito** (era 05/08) | [x] Salvato — `post-2026-08-10-tony-bloom-liquidita.md`. Pronto per pubblicazione lunedì 10/08 |
| ~~05/08~~ → **12/08** | ~~Mer~~ Mer | Carosello | EN | Portfolio giochi: perché più titoli non significa più revenue (framework PAS, spunto Lezione 8 MLR) | Sì — carosello PDF (workflow NotebookLM, notebook dedicato "LinkedIn Caroselli — Alberto") | 10/08 (Lun) | [x] Schedulato su LinkedIn nativo per mercoledì 12/08 ore 12:15 — `carosello-2026-08-12-portfolio-giochi.md`. Cifra "6 titoli" non verificabile su fonte pubblica, sostituita da meccanismo anonimizzato. ⚠️ Da verificare a posteriori: layout slide 4 (testo in basso, diverso dalle altre) |
| ~~07/08~~ → ~~14/08~~ | ~~Ven~~ Ven | **Newsletter N2 — The Betting Edge** | IT | Delibera AGCOM 85/26/CONS — approfondimento | Sì — copertina con foto, tag alt applicato | 12/08 (Mer) | [x] **Pubblicato il 14/08/2026** — `newsletter-2026-07-24-n2-agcom-85-26-cons.md` + post di accompagnamento `post-2026-08-14-newsletter-n2-agcom-accompagnamento.md` + copertina `alberto-lattuada-newsletter-n2-agcom-cover-ricca.png` |
| ~~31/07~~ → ~~14/08~~ | ~~Ven~~ | Carosello | EN | Claude per una proposta commerciale mercato IT regolamentato (Atto 3, anonimizzato) | Sì — carosello PDF (workflow Canva/NotebookLM) | 12/08 (Mer) | [x] **ALB-104 — chiusa 03/09** (decisione di Alberto: non si recupera). Nessun testo mai scritto |
| ~~03/08~~ → ~~17/08~~ | ~~Lun~~ | Post testo | IT | La contraffazione dei giochi cresce col mercato legale | No | 13/08 (Gio) | [x] **ALB-105 — chiusa 03/09** (decisione di Alberto: non si recupera). Nessun testo mai scritto |
| ~~07/08~~ → **21/08** | ~~Ven~~ Ven | Carosello | IT | Come verificare la certificazione di un provider | Sì — carosello PDF (NotebookLM) | 19/08 (Mer) | [x] **Schedulato (20/08)** — 21/08 ore 12:00. File in `grafiche/2026-08-21-certificazione-provider-carosello.pdf`. Link newsletter nel primo commento: da aggiungere manualmente da Alberto al momento della pubblicazione |
| ~~07/08~~ → **21/08** | ~~Ven~~ Ven | **Newsletter N3 — The Betting Edge** | IT | Certificazione provider: guida tecnica per CDO | Sì — copertina + 1 infografica inline | 19/08 (Mer) | [x] **Schedulata (20/08)** — 21/08 ore 7:00-9:00, con post di accompagnamento in coda. File in `newsletter-2026-08-21-n3-certificazione-provider.md` + `post-2026-08-21-newsletter-n3-accompagnamento.md` |
| ~~10/08~~ → **24/08** | ~~Lun~~ Lun | Sondaggio | IT | La proroga concessioni fisico avvantaggia soprattutto... | No | ~~20/08 (Gio)~~ → ~~22/08 (Sab)~~ → **23/08** | [x] **Pubblicato/schedulato (24/08, ore 10:30)** — `sondaggio-2026-08-24-proroga-concessioni-fisico.md`. Angolo BDM/aggregator, fonte Jamma 08/06 + Sitiscommesse 10/08 |
| ~~14/08~~ → **28/08** | ~~Ven~~ Ven | Post con immagine | IT | Lo stallo non è neutrale (chiude Blocco 3) | Sì — main image Gemini+HTML | ~~26/08 (Mer)~~ → **23/08** | [x] **Pubblicato/schedulato (28/08)** — `post-2026-08-28-stallo-non-neutrale.md` + `grafiche/alberto-lattuada-stallo-distanze-gioco-fisico-adm.png`. Angolo: conflitto distanze minime MEF 100/200m vs AGSI 250m, modello ACCA, agganciato al sondaggio 24/08 |
| ~~17/08~~ → **31/08** | ~~Lun~~ Lun | Sondaggio | EN | Cost visibility sull'integrazione giochi (angolo scelto al posto del confronto stack, aggancia post+N4 del 04/09) | No | ~~27/08 (Gio)~~ → **29/08 (Sab, recupero weekend)** | [x] **Pubblicato/schedulato (29/08)** — `sondaggio-2026-08-31-costo-integrazioni.md`. Solo pubblico, nessun DM Sales Navigator |
| ~~21/08~~ → **04/09** | ~~Ven~~ Ven | Post testo (assorbe l'accompagnamento) | EN | I 3 costi nascosti che i CDO non pesano (Atto 3) | No | 02/09 (Mer) | [x] **ALB-100 — deciso 03/09**: questo post EN diventa l'unico accompagnamento di N4 (chiude già con "in this week's edition of The Betting Edge, in Italian"). Il vecchio accompagnamento IT generico è superato, non si pubblicano entrambi. Testo pronto in `post-2026-09-04-hidden-costs-integration.md` |
| ~~21/08~~ → **04/09** | ~~Ven~~ Ven | **Newsletter N4 — The Betting Edge** | IT | Il costo reale di un'integrazione multipla: cosa i CDO non vedono alla firma | Sì — copertina (foto + card, template N2) + 1 immagine inline | 02/09 (Mer) | [x] **ALB-99 — chiusa 03/09**, `newsletter-2026-09-04-n4-costo-integrazione-multipla.md` (1.183 parole). Accompagnamento superato (vedi riga ALB-100 sopra). Tesi: l'integrazione è una porta a senso unico. Copertina: `grafiche/alberto-lattuada-newsletter-n4-costo-integrazione-cover.png` (hook diverso dall'H1, vedi `feedback_grafiche_hook_diverso_da_titolo`). Immagine inline: `grafiche/alberto-lattuada-costo-integrazioni-game-aggregator.png` (via NotebookLM, brief in `grafiche/inbox/n4-confronto-integrazioni-notebooklm-brief.md`), confermata da Alberto — segnaposto nel testo già puntava al nome file corretto |
| ~~24/08~~ → **07/09** | ~~Lun~~ Lun | Post con immagine | EN | Catena di responsabilità partner/aggregatore nei 5 mercati EU (angolo scelto al posto del tema originale) | Sì — main image, catena Operator→Partner→Sub-provider | 03/09 (Gio) | [x] **ALB-101 — programmato (03/09)** per il 07/09, `post-2026-09-07-partner-liability-chain.md` + `grafiche/alberto-lattuada-partner-liability-chain-igaming.png` |
| ~~28/08~~ → ~~11/09~~ → **14/09** | ~~Ven~~ Lun | Carosello | EN | Checklist compliance per un nuovo mercato (chiude Blocco 4) | Sì — grafica prodotta con pipeline locale HTML dopo 2 tentativi NotebookLM scartati: `grafiche/Market entry compliance checklist iGaming licensing Alberto Lattuada.pdf` | fatto | [x] **ALB-102** — **Pubblicato (13/09, confermato da Alberto)**. Testo/PDF/caption in `carosello-2026-09-14-checklist-compliance-nuovo-mercato.md`. In coppia con N5 (**ALB-103**) |
| ~~11/09~~ → **14/09** | ~~Ven~~ Lun | **Newsletter N5 — The Betting Edge** | IT | Checklist compliance iGaming: cosa verificare prima di entrare in un nuovo mercato | Sì — copertina: `grafiche/alberto-lattuada-newsletter-n5-checklist-compliance-cover.png` | fatto | [x] **ALB-103** — **Pubblicata (13/09, confermato da Alberto)**, schedulata per lunedì 14/09 ore 11:00. Testo in `newsletter-2026-09-14-n5-checklist-compliance-nuovo-mercato.md`, post di accompagnamento in `post-2026-09-14-newsletter-n5-accompagnamento.md`. Chiude Blocco 4. Prima edizione a cadenza settimanale |

**Nota Blocco 2 (EN, lead gen) — superata il 17/08:** il vincolo Sales Navigator ("nessun DM finché Alberto non dà il via libera") è caduto il 09/08/2026 con il via libera esplicito, e il primo invio reale è del 10/08 (53 lead, esito positivo). Dal 17/08 l'outbound ha un metodo scritto: `content-strategy/lead-generation-outbound.md`. Resta valida la regola sull'approvazione del singolo messaggio — lo sblocco riguardava lo strumento, non il testo. Vedi la sezione "Batch outbound" sotto.
**Nota Blocco 4 (13/07, slittato 14/07):** nel piano precedente tornava "a regime" (3 post/settimana) — deciso il 13/07 di tenerlo a 2 post/settimana come i blocchi precedenti, mercoledì 02/09 e 09/09 spostati in backlog (sotto).

---

## Batch outbound (dal 17/08/2026)

Un batch di 20-30 DM per blocco editoriale, con la domanda di ricerca sul tema del blocco in corso. Non aggiunge slot di contenuto: si innesta sui blocchi esistenti e usa i pezzi già in calendario come materiale del passo 4.

Metodo: `content-strategy/lead-generation-outbound.md` · Testi: `content-strategy/outreach-domanda-ricerca.md` · Stato contatti: `content-strategy/lead-tracker-outbound.md`

**Regola "creare entro" applicata ai batch:** la domanda va formulata entro il **giovedì precedente l'apertura del blocco**, così il DM parte il primo giorno utile e le risposte arrivano mentre si scrivono i contenuti.

| Batch | Blocco | Tema della domanda | Bacino | Volume | Pezzo di ritorno (passo 4) | Formulare entro | Stato |
|---|---|---|---|---|---|---|---|
| 1 | Blocco 3 (IT, dal 17/08) | Certificazione provider / concessioni | Rete 1° grado + iscritti newsletter | 20-30 | Newsletter N3 "Certificazione provider: guida tecnica per CDO", 21/08 | ~~13/08~~ **subito** | [~] **In pausa dal 18/08** — 6/18 Marco inviati (3 diretto BD, 1 referral, 2 ricerca soft), Giulia non ancora avviata. Si aspettano le risposte prima di riprendere |
| 2 | Blocco 4 (EN, dal 31/08) | Rischio compliance su più integrazioni dirette in parallelo (estensione EN/multi-mercato del pattern certificazione, Batch 1) | Marco CDO-GM, sotto-selezione BE/CZ/DE/IE (pool 189, esclusi contatti Batch 1) | 20-30 | Post "3 hidden costs" + N4, 04/09 | ~~27/08 (Gio)~~ → ~~29/08~~ | [~] **In attesa (30/08) — decisione di Alberto**: non si invia ora, si aspetta prima di vedere come gira organicamente il sondaggio del 31/08. Tema/bacino/testo restano pronti in `content-strategy/outreach-domanda-ricerca.md`, selezione nominativi non ancora fatta (blocco: Sales Navigator è manuale, serve l'export/scorrimento di Alberto) |

**Batch 1 parte a blocco già aperto.** La regola "creare entro" avrebbe voluto la domanda pronta il 13/08, ma il metodo è nato il 17/08. Conseguenza operativa: la finestra tra invio e pezzo di ritorno è di 3-4 giorni (N3 esce il 21/08), stretta ma praticabile. Se le risposte non arrivano in tempo, il passo 4 slitta al carosello "Come verificare la certificazione di un provider" dello stesso giorno o al post di chiusura del 28/08 — non si accelera il contenuto per far tornare il batch.

**Fatto (18/08/2026):**

- [x] Ricerche Sales Navigator salvate: Marco 189 pool → 18 target, Giulia 148 pool → 12 target — dettaglio in `content-strategy/ricerche-sales-navigator-icp.md`
- [x] Domande confermate su fatti reali (non ipotesi inventate) — Marco: pattern deal bloccati per certificazione; Giulia: tesi dell'articolo Jamma sui giochi falsi
- [x] Prima ondata Marco inviata: 6/18, tre track (diretto BD, referral, ricerca soft) — esito in `content-strategy/outreach-domanda-ricerca.md`

**In pausa — non riprendere senza ok esplicito di Alberto:**

- [ ] Restanti 12 destinatari Marco
- [ ] Selezione destinatari Giulia (0/12)
- [ ] Popolare il tracker oltre i 6 già registrati

**Registro:** Batch 1 Marco residui → **ALB-106**, selezione Giulia → **ALB-107**. Entrambe senza scadenza su Linear, perché il batch è in pausa per decisione di Alberto: una data qui sarebbe inventata. Quando l'invio prende una data certa, si mette la due date sulla issue e ALDO la porta nel brief. Niente DM Slack schedulati a mano (vedi regola remind riscritta in testa al file).

---

## Checkpoint analytics — fine agosto (task trasversale, prima di Settembre)

**Nota (29-30/08):** verificato lo stato reale — `buyer-voice.md` e `lead-tracker-outbound.md` sono fermi al 18/08 (i 6 contatti Batch 1 restano `inviato`, zero risposte: niente di nuovo da validare lì).

**Chiuso il 30/08 con dati reali** — Alberto ha fornito l'export aggregato (15/08-28/08) e il dettaglio per-post (salvataggi/visite profilo/follower) sui due contenuti a maggior reach del periodo. Dettaglio completo in `analytics-performance.md`, sezioni "Finestra 15/08-28/08" e "Dettaglio per singolo post".

- [x] **Cadenza settembre**: crescita "a picchi" (1-2 contenuti trainano la maggioranza del reach in entrambe le finestre osservate), non da volume. **Decisione: restare a 2 post/settimana** anche a settembre (Blocco 5/6), mercoledì resta saltato. Nessun segnale nei dati che giustifichi tornare a 3/settimana.
- [x] **Buyer persona Marco/Giulia**: primo confronto reale disponibile. Paul Gauselmann (22/08, pubblico 35-45% gambling) converte visite profilo → follower al 43% (6/14); Tony Bloom (10/08, pubblico 24% finance/10% gambling) converte solo al 9% (2/22) ma genera più salvataggi in assoluto (4 vs 2) — reach ampio fuori target salva ma non fidelizza, reach più piccolo in target fidelizza meglio. Non conclusivo su Marco/Giulia nello specifico (nessuna risposta buyer-voice ancora arrivata), ma primo segnale utile: contenuti su figure/aziende di settore riconoscibili sembrano trattenere meglio l'audience gambling di temi "valore" astratti.

Resta aperto, non bloccante: dettaglio salvataggi/visite profilo non ancora pullato su Varenne, "Lo stallo non è neutrale", carosello certificazione provider, Portfolio giochi, Licensing collo di bottiglia — utile per un quadro più completo ma non necessario per le due decisioni sopra.

- [ ] **Entro Ven 28/08** — esportare/rivedere le analytics dei contenuti pubblicati luglio-agosto (impressions qualificate, salvataggi, visite profilo da target, nuove connessioni rilevanti — non le impression grezze, vedi `../CLAUDE.md` KPI reali)
- [ ] **Confermare o rivedere** la cadenza di Settembre (Blocco 5/6, sotto) sulla base dei dati: pieno regime 3 post/settimana solo se i segnali lo giustificano, altrimenti resta a 2 post/settimana
- [ ] Stesso checkpoint utile per il task aperto "validare buyer persona Marco/Giulia sui dati reali" (Lezione 6 MLR) — farli insieme
- [ ] **Fonte di dati nuova (dal 17/08):** le risposte al batch outbound finiscono in `../02-softswiss/intelligence/buyer-voice.md`. Il checkpoint buyer persona era bloccato da "mancano dati reali di engagement" e l'export LinkedIn non li contiene (vedi `analytics-performance.md`, nota finale) — le righe raccolte col batch 1 sono il primo dato reale disponibile. Portarle al checkpoint del 28/08

---

## Settembre/ottobre — confermato a 2 post/settimana (14/09 – 02/10)

**Confermato dal checkpoint analytics (chiuso 30/08):** Blocco 5 e Blocco 6 restano a 2 post/settimana come i blocchi precedenti — nessun segnale nei dati che giustifichi tornare a 3/settimana. Mercoledì 16/09, 23/09 e 30/09 saltano, spostati in backlog grafiche sotto (stesso trattamento dei mercoledì saltati nei blocchi precedenti). Aggiornato 08/09/2026: la tabella era rimasta ferma alla versione "provvisoria" nonostante la decisione del 30/08 — corretto in fase di verifica task Linear. **Aggiornato 11/09/2026:** il mercoledì 16/09 è stato eccezionalmente riattivato per il recupero del post di apertura Blocco 5 (slittamento weekend su Blocco 4, vedi nota in testa al file) — 23/09 e 30/09 restano saltati.

| Pubblica | Giorno | Formato | Lingua | Contenuto | Grafica | Creare entro | Stato |
|---|---|---|---|---|---|---|---|
| ~~31/08~~ → ~~14/09~~ → ~~16/09~~ → ~~18/09~~ | ~~Lun~~ ~~Mer~~ ~~Ven~~ | Post testo | IT | Esports betting +91% e gli operatori ADM non ci sono | No | ~~14/09 (Lun)~~ → ~~17/09 (recupero /agenda)~~ | [x] **ALB-122 — chiusa il 30/09/2026** (decisione di Alberto: non si recupera, il ciclo si chiude il 02/10 e il tiro è la competenza regolatoria). Mai prodotto (recuperare/riscrivere/chiudere) |
| ~~04/09~~ → ~~18/09~~ | ~~Ven~~ ~~Ven~~ | Carosello | IT | Come integrare esports in un'offerta già strutturata (Atto 3) | Sì — carosello PDF (workflow Canva/NotebookLM) | ~~16/09 (Mer)~~ → ~~17/09 (recupero /agenda)~~ | [x] **ALB-123 — chiusa il 30/09/2026** (decisione di Alberto: non si recupera, il ciclo si chiude il 02/10 e il tiro è la competenza regolatoria). Mai prodotto |
| ~~04/09~~ → ~~18/09~~ | ~~Ven~~ ~~Ven~~ | **Newsletter N6 — The Betting Edge** | IT | Esports betting: il giocatore non è un bettor tradizionale (rinumerata da N4 il 13/07, poi N5→N6 il 01/09 per la cadenza settimanale — corretto qui l'08/09, era rimasta a "N5") | No (testo + immagini inline con tag alt) | ~~16/09 (Mer)~~ → ~~17/09 (recupero /agenda)~~ | [x] **ALB-124 — chiusa il 30/09/2026** (decisione di Alberto: non si recupera, il ciclo si chiude il 02/10 e il tiro è la competenza regolatoria). Mai prodotto |
| ~~07/09~~ → **21/09** | ~~Lun~~ Lun | Post testo (era Sondaggio, cambiato nel piano il 01/09 — corretto qui l'08/09) | EN | Criterio che pesa di più nell'espansione in un nuovo mercato regolamentato (normativa locale / partner tecnologico già presente / tempo di certificazione / costo di ingresso) | No | ~~17/09 (Gio)~~ → **21/09 (recupero /agenda)** | [ ] **ALB-125** — da sviluppare oggi, pubblicazione prevista oggi stesso. Cambiato da sondaggio a post: nessun motore outbound attivo dietro, i due sondaggi EN senza DM di supporto (03/08, 31/08) sono rimasti sotto i 3 voti |
| ~~11/09~~ → **25/09** | ~~Ven~~ Ven | Post testo | EN | Un aggregatore che funziona in un mercato non basta per il prossimo (Atto 2) | No | 23/09 (Mer) | [x] **ALB-126** — **Pubblicato il 25/09** (confermato da Alberto). Cambio di tiro del 25/09: competenza regolatoria, niente aggregatore. `post-2026-09-25-licence-where-not-what.md` + `grafiche/2026-09-25-licence-where-not-what-cover.png` |
| **25/09** (nuova, 01/09/2026 — mancante qui, aggiunta l'08/09) | Ven | **Newsletter N7 — The Betting Edge** | IT | Scegliere un game aggregator per più mercati regolamentati: perché la scelta cambia da IT a DE a BE | No | 23/09 (Mer) | [x] **ALB-127** — **Pubblicata il 25/09** (confermato da Alberto). "Mercati regolamentati iGaming: cosa cambia davvero tra Italia, Germania e Belgio". `newsletter-2026-09-25-n7-mercati-regolamentati-it-de-be.md` + copertina `grafiche/alberto-lattuada-newsletter-n7-mercati-regolamentati-cover.png` + infografica inline `grafiche/alberto-lattuada-newsletter-n7-scheda-mercato-germania.png` + accompagnamento `post-2026-09-25-newsletter-n7-accompagnamento.md`. Firma senza qualifica, solo nome e rimando al profilo (decisione di Alberto) |
| ~~14/09~~ → **28/09** | ~~Lun~~ Lun | Post testo | EN | Dopo la firma in un nuovo mercato, il vero lavoro comincia (Atto 3) | No | 24/09 (Gio) | [x] **ALB-128** — **Programmato il 25/09 per lun 28/09** (confermato da Alberto). "After the licence, the rules keep moving". `post-2026-09-28-rules-keep-moving.md` + `grafiche/2026-09-28-rules-keep-moving-cover.png`. Rimanda a N8. **Uscito alle 11:00 e rimosso lo stesso giorno su richiesta di Gretta Kockonan (Softswiss)**: N8 resta senza un post che la annunci |
| ~~18/09~~ → **02/10** | ~~Ven~~ Ven | Carosello | EN | 5 mercati, 1 ciclo: cosa resta uguale e cosa cambia (chiusura Atto 1/2/3) | Sì — carosello PDF (pipeline HTML locale) | 30/09 (Mer) | [x] **ALB-129 — chiusa il 07/10/2026 via /agenda** (la linea è cambiata, N8 riassegnata ad ALB-173). **SOSPESA il 02/10 (decisione di Alberto): non esce, confronta i cinque mercati del perimetro BDM Softswiss. Si ripensa la linea da lunedì 05/10.** Testo pronto dal 30/09. Tema: cosa resta uguale (licenza, quattro livelli) e cosa cambia (la fase del ciclo) nei cinque mercati, 9 slide EN, chiude con rimando a N8. `carosello-2026-10-02-cinque-mercati-fasi-ciclo.md` + `grafiche/Regulated iGaming markets in Europe 2026 five phases of the regulatory cycle Alberto Lattuada.pdf`. Mancano: anti-AI EN, fact-check esterno (stessi due punti di N8), link N8 nel primo commento |
| ~~18/09~~ → **02/10** | ~~Ven~~ Ven | **Newsletter N8 — The Betting Edge** | IT | Mercati regolamentati Europa (IT/DE/BE/CZ/IE) a confronto — chiusura ciclo (rinumerata da N5 il 13/07, poi N6→N8 il 01/09 per la cadenza settimanale — corretto qui l'08/09, era rimasta a "N6") | Sì — copertina + infografica inline | 30/09 (Mer) | [x] **ALB-130 — chiusa il 07/10/2026 via /agenda** (la linea è cambiata, N8 riassegnata ad ALB-173). **SOSPESA il 02/10 (decisione di Alberto): non esce, confronta i cinque mercati del perimetro BDM Softswiss. Si ripensa la linea da lunedì 05/10.** Testo pronto dal 30/09. Tesi scelta da Alberto il 30/09: cinque mercati, cinque fasi del ciclo regolatorio (IE apertura, DE valutazione, IT attuazione, BE stretta, CZ stabilità), con la riga "fase e prossima data" aggiunta alla scheda di N7. `newsletter-2026-10-02-n8-mercati-regolamentati-fasi.md` + accompagnamento `post-2026-10-02-newsletter-n8-accompagnamento.md` + copertina `grafiche/alberto-lattuada-newsletter-n8-fasi-mercati-cover.png` + infografica `grafiche/alberto-lattuada-newsletter-n8-fasi-mercati-regolamentati.png`. Mancano: Pangram, fact-check esterno sui due punti a fonte secondaria (blocchi belgi agli intermediari, seconda modifica GlüStV), pubblicazione |

---

## Blocco 7 — Come far rendere un casinò online (dal 05/10/2026)

Linea decisa il 02/10/2026, dettaglio in `piano-editoriale-2026.md`, sezione "Blocco 7". Lettore Head of Casino/Product; Italia sì negli esempi, DE/BE/CZ/IE no; ogni pezzo chiude con "le domande da fare al tuo fornitore".

| Pubblica | Giorno | Formato | Lingua | Contenuto | Grafica | Creare entro | Stato |
|---|---|---|---|---|---|---|---|
| 06/10 | Mar | Post con immagine | EN | Brazil gave its football clubs ten days to take betting sponsors off their shirts | Sì, pronta | 05/10 (Lun, check fatti) | [x] **ALB-172** — pubblicato/programmato (04/10) |
| 09/10 | Ven | **Newsletter N8 — The Betting Edge** | IT | Casinò online: le 5 metriche del catalogo giochi da controllare ogni mese | Sì — copertina + infografica | 07/10 (Mer) | [x] **ALB-173 — pubblicata/programmata** (confermato da Alberto il 04/10). `newsletter-2026-10-09-n8-metriche-catalogo-casino.md` + accompagnamento + copertina + infografica. Rivista dopo Codex high e SOL (03/10), Quillbot ok |
| 09/10 | Ven | Carosello | EN | 5 casino catalogue metrics every Head of Casino should check monthly | Sì — carosello PDF (pipeline HTML, copertina a foto) | 07/10 (Mer) | [x] **ALB-174** — pubblicato il 09/10 (confermato da Alberto): `carosello-2026-10-09-casino-catalogue-metrics.md` + `grafiche/5 casino catalogue metrics every Head of Casino should check monthly.pdf` (10 slide). Primo carosello del pilota grafiche a foto, copertina A |
| 13/10 | Mar | Post con immagine | IT | ~~Catalogo del casinò online: come decidere quali giochi togliere~~ → Il bonus visto dalla sala: chi entra con il bonus e chi resta | Sì — template post singolo | ~~09/10 (Ven)~~ → 12/10 (Lun) | [x] **ALB-175 — programmato da Alberto il 12/10 per martedì 13/10 alle 12:00.** `post-2026-10-13-bonus-visto-dalla-sala.md` + copertina a foto `grafiche/alberto-lattuada-bonus-casino-online.png` (alternativa classica `grafiche/2026-10-13-bonus-visto-dalla-sala-cover-classica.png`). **12/10: tema cambiato da Alberto** con la prima idea in riserva, perché quello vecchio si sovrapponeva all'idea interna del 30/09 (sostituzione della coda che non rende) |
| 16/10 | Ven | **Newsletter N9 — The Betting Edge** | IT | ~~Tornei e jackpot nel casinò online: come capire se portano giocatori nuovi o spostano solo spesa~~ → Tornei e jackpot nel casinò online: come capire se stanno lavorando per te | Sì — copertina | 14/10 (Mer) | [ ] **ALB-176** — da sviluppare. Titolo cambiato il 12/10 (angolo "come farli rendere") |
| 20/10 | Mar | Post con immagine | EN | ~~New game releases: how many are still played 90 days later?~~ → New game releases: what to measure in the first 90 days | Sì — template post singolo | 16/10 (Ven) | [ ] **ALB-177** — da sviluppare. Titolo cambiato il 12/10 (misurare le uscite, non sceglierle) |
| 23/10 | Ven | **Newsletter N10 — The Betting Edge** | IT | ~~Dalla sala al casinò online: cosa cercano i giocatori di AWP e VLT~~ → Dati ADM sul casinò online: cosa dicono e cosa non dicono a un Head of Casino | Sì — copertina + infografica inline | 21/10 (Mer) | [x] **ALB-178** — programmata il 22/10 per ven 23/10 alle 11:15. Tesi: i resoconti mensili ADM dicono quanto si gioca e chi incassa, non cosa vuole chi gioca. Fact-check, Codex e Astra (#104) fatti. File `newsletter-2026-10-23-n10-dati-adm-casino-online.md`, post `post-2026-10-23-newsletter-n10-accompagnamento.md` |

---

## Backlog grafiche (posticipate dal ritmo ridotto)

Non si perdono: si producono con la pipeline workspace quando si libera uno slot o si torna a regime. Nomi file e tag alt SEO: tabella "Grafiche" in `piano-editoriale-2026.md`.

| Origine | Contenuto | Stato |
|---|---|---|
| 29/07 (Mer, saltato — era 15/07) | 4 bug strutturali del mercato ADM | [ ] **Testo approvato + fact-checked (12/07)** — `grafica-backlog-bug-strutturali-adm.md` — manca solo login NotebookLM + generazione (istruzioni "come riprendere" nel file) |
| 05/08 (Mer, saltato — era 22/07) | La piramide economica del betting (EN) | [ ] In backlog |
| 12/08 (Mer — era 29/07) | 5 usi concreti dell'AI nel processo BDM (EN) | [ ] In backlog — **spostato qui il 01/08**: era rimasto attivo per errore nel piano nonostante il taglio mercoledì. Il 07/08 lo slot del 12/08 è stato assegnato al recupero del carosello Portfolio giochi, quindi resta in backlog a maggior ragione |
| 19/08 (Mer, saltato — era 05/08) | Filiera della contraffazione (IT) | [ ] In backlog |
| 26/08 (Mer, saltato — era 12/08) | Chi tiene quota nel gioco fisico italiano (IT) | [ ] In backlog |
| 02/09 (Mer, saltato — era 19/08 — Blocco 4) | Costo totale di ownership: 3 integrazioni vs 1 (EN) | [ ] In backlog — nuovo, da estensione ritmo ridotto decisa 13/07 |
| 09/09 (Mer, saltato — era 26/08 — Blocco 4) | Mappa requisiti certificazione provider EU (EN) | [ ] In backlog — nuovo, da estensione ritmo ridotto decisa 13/07 |
| Confronto esports globale vs mercato ADM — **primo test video 9:16** (IT), nessuno slot fisso | [ ] In backlog — spostato qui l'08/09 in seguito alla conferma 2 post/settimana (checkpoint 30/08); il mercoledì 16/09 (unico slot disponibile) è stato riassegnato l'11/09/2026 al post di apertura Blocco 5 (recupero weekend) — il test video resta da schedulare al prossimo mercoledì libero |
| 23/09 (Mer, saltato — Blocco 5) | Come si valuta un game aggregator per più mercati insieme (EN) | [ ] In backlog — spostato qui l'08/09 in seguito alla conferma 2 post/settimana (checkpoint 30/08) |
| 30/09 (Mer, saltato — Blocco 6) | Infografica di chiusura: il ciclo terreno-scelta-dopo la firma su 5 mercati EU (EN) | [ ] In backlog — spostato qui l'08/09 in seguito alla conferma 2 post/settimana (checkpoint 30/08) |

---

## Prossimi task (in ordine)

1. **14-22/07:** nessuna attività LinkedIn (solo Softswiss) — nessuna eccezione: il sondaggio IT non esce più prima delle ferie, slitta al 27/07.
2. ~~Lun 27/07: sondaggio IT "perché i giocatori esperti scelgono i siti non regolamentati"~~ — **deciso il 02/08: non si pubblica**. Blocco 1 IT chiude senza questo pezzo.
3. ~~Ven 31/07: post AGCOM 85/26/CONS~~ — **deciso il 02/08: non si pubblica**. Blocco 1 IT chiude senza questo pezzo.
4. ~~Gio 30/07 (creare entro): sviluppare il sondaggio EN "chi crea davvero valore" per il 03/08~~ — **pubblicato**, schedulato lunedì 03/08 ore 10:30 (`sondaggio-2026-08-03-chi-crea-valore.md`). Alberto ha confermato il 02/08 di essere partito da qui, saltando i due pezzi IT sopra.
5. ~~Lun 03/08: carosello "Portfolio giochi" per Mer 05/08~~ · ~~Mer 05/08: post Tony Bloom + newsletter N2 per il 07/08~~ — **nessuno dei tre prodotto.** Recuperati nella settimana 10-14/08 (decisione del 07/08), il resto del calendario non si muove.
6. ~~Subito (weekend 08-09/08): sviluppare il post EN Tony Bloom per Lun 10/08~~ — **fatto**, `post-2026-08-10-tony-bloom-liquidita.md`, pronto per pubblicazione.
7. ~~Lun 10/08 (creare entro): carosello "Portfolio giochi" (framework PAS) per Mer 12/08~~ — **testo fatto** (10/08), `carosello-2026-08-12-portfolio-giochi.md`. Cifra "6 titoli" non verificabile, sostituita da meccanismo anonimizzato. Resta impaginazione grafica (Canva/NotebookLM) e autocontrollo anti-AI EN.
8. ~~Mer 12/08 (creare entro): chiudere newsletter N2 (AGCOM) + carosello "Claude proposta commerciale IT" per Ven 14/08~~ — **N2 fatta**, revisione anti-AI completata il 13/08 (2 trattini lunghi e 1 doppione "Non è X. È Y." corretti nel corpo). Resta la conferma finale di Alberto prima della pubblicazione. Carosello "Claude proposta commerciale IT" ancora da sviluppare.
9. ~~Entro Ven 14/08 (decisione, non produzione): N3 resta al 21/08 a 7 giorni da N2, oppure slitta al 28/08?~~ — **deciso il 13/08: N3 resta al 21/08**, accettato lo strappo di 7 giorni una tantum.
10. **Lun 17/08:** Blocco 3 IT apre regolarmente — nessuno slittamento a valle del recupero.

## Task trasversale — buyer persona

- [ ] **Monitorare chi interagisce realmente** con i contenuti pubblicati — le buyer persona Marco/Giulia sono ipotetiche, da validare sui dati reali
- [ ] **Checkpoint fine agosto** — unificato con "Checkpoint analytics — fine agosto" sopra: stessa data, stessi dati, un solo passaggio invece di due
- [x] **Buyer voice da call reali** — aggiunto 23/07/2026: `../02-softswiss/intelligence/buyer-voice.md` raccoglie domande/obiezioni/timori reali dei prospect, alimentato call dopo call dal workflow `post-call` (Fase 4d). Al checkpoint di fine agosto, usarlo come secondo riscontro oltre alle analytics per validare/correggere Marco e Giulia

## Come aggiornare

Ogni volta che un contenuto viene sviluppato e salvato, spuntare la riga e collegare il file prodotto. Ogni volta che viene pubblicato, aggiornare lo stato da "Salvato" a "Pubblicato". Questa task list segue `piano-editoriale-2026.md`: se il piano cambia, aggiornare prima il piano e poi questa lista.
