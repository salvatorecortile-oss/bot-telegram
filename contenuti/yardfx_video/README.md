# Kit video YardFX — procedura di montaggio

Kit grafico: `yardfx.py` (`import yardfx as Y`). Font in `fonts/` (tutti OFL). Candele di prova in `candele_esempio.json`.
Stile: `../GUIDA_STILE_YARDFX.md`. Libreria dei video modello: https://claude.ai/artifact/6yztDxv7dCxcrsRM5jqtHc

Quando Salvatore incolla un prompt del calendario, segui questi passi. Lui lavora e non risponde: non fermarti a chiedere.

## 1. Script
- Paragrafi brevi separati da una riga vuota. Ogni paragrafo diventa una scena.
- La prima frase è il gancio, con il dato o la frase più forte.
- Numeri scritti in lettere per la voce ("quattromila e cento").
- Nessuna previsione certa: usa "di solito".

## 2. Voce: dal 18/11 la genera Claude con Speechify, voce «salvatore»
- Scelta di Salvatore (18/11/2026): **si usa sempre la voce «salvatore» di Speechify**, al posto di Enea. Manda lo script in chat (blocco da copiare) e poi vai avanti senza aspettare un MP3.
- `words, caratteri = Y.voice_speechify('script.txt', cartella)` crea `voce.mp3` e `words.json` con i tempi esatti di ogni parola presi da Speechify: niente allineamento da fare. Una richiesta per paragrafo, con una pausa naturale tra i paragrafi.
- La chiave API non va mai scritta nel codice né in chat: la aggiunge il proxy della sessione sulle richieste a `api.speechify.ai`. Piano gratuito: circa 500.000 caratteri al mese, un video ne usa 600-800.
- Esempio completo: `esempi/strategia4_scatola.py`.
- Solo se Salvatore manda lui un MP3 (es. vecchia voce Enea di ElevenLabs): tempi con `Y.words_aligned('voce.mp3', testo)` o, senza crediti ElevenLabs, `Y.words_aligned_offline(mp3, testo)` + aggancio ai tratti di voce (`Y.speech_segments`).
- **Non usare `words_from_script`**: stima i tempi dalle pause e sbaglia di 1-2 s verso la fine.
- Ogni scena inizia sulla **prima parola del suo paragrafo** e resta finché la voce non ha finito quel paragrafo.
- Ogni scritta compare sulla parola che la nomina (`T(i)`). Se una scena sembra corta, non anticipare la successiva: il cambio scena lo decide la voce.

## 3. Storyboard (scrivilo prima del codice)
Per ogni scena indica:
- il **mondo**;
- il capitolo (candeline n/tot + nome a mano);
- l'**elemento protagonista**;
- la parola della voce che lo fa comparire;
- le parole chiave dei sottotitoli.

### I 3 mondi: ogni video ne alterna almeno 2, di solito 3
| Mondo | Ispirato a | Fondo | Per cosa |
|---|---|---|---|
| **NOTTE** | video 1 + 4 | `night_bg` (blu notte, raggi, costellazione, griglia di particelle) | gancio, numeri grandi, settimana, chiusura |
| **TERMINALE** | video 2 + 5 + 6 | `term_bg` (grafite con griglia a punti) + `price_widget` fisso in alto a destra | dati, calendario economico, grafici, trade, setup |
| **QUADERNO** | r601 + video 3 | `grid_paper` (carta a quadretti) | spiegare il perché, regole, errori, mindset |

Extra da usare 1 volta al massimo:
- `yellow_bg` (blocco giallo) per il colpo di scena;
- `cream_bg` per un mindset.

Cambio di mondo: sempre con `circle_wipe` (0,4 s).

### Firme fisse, in tutti i mondi
- `chapter_candles` (al posto della barra del tempo).
- `captions` parola per parola con la parola chiave nel riquadro oro.
- `gold_candle` in apertura e/o chiusura.
- `disclaimer`.
- Mai: barra del tempo, pillola "YARDFX · XAUUSD", statuetta/pupazzo 3D, screenshot incollati, loghi, musiche o foto di altri creator.

### Catalogo degli elementi
| Elemento | Funzione | Mondo | Usalo per |
|---|---|---|---|
| Titolo misto corsivo + bastone | `mixed_title`, `serif_heading` | tutti | ganci, titoli dei capitoli |
| Numero luminoso / che conta / che rotola | `glow_text`, `big_counter`, `number_roll` | Notte | il dato, il totale pips, l'orario |
| Faretto + icona luminosa | `spotlight`, `glow_icon` | Notte | l'oggetto del video (orologio, banca, lingotto) |
| Linea del tempo a nodi | `timeline_nodes` | Notte | settimana, giorni dei dati |
| Settimana a schede | `week_strip` | Notte/Terminale | anteprime, recap per giorno |
| Scheda app in prospettiva + lente | `ui_card`, `perspective`, `map_point`, `zoom_callout` | Terminale | calendario economico, conto MT5 |
| Widget prezzo | `price_widget` | Terminale | sempre visibile nelle scene Terminale |
| Etichetta ✓/✕ | `chip` | Terminale | sopra/sotto le attese, giusto/sbagliato |
| Barre scenario | `prob_bars` | Terminale | due scenari (se alto / se basso) |
| Quadrante a segmenti | `dial` | Notte/Terminale | rischio, volatilità, % del conto |
| Grafico con zone e livelli | `candles_chart` | Terminale | livelli, setup, trade (candele vere) |
| Smartphone inclinato | `phone` | Terminale | mostrare un grafico o un'app "dal telefono" |
| Scheda trade | `trade_card` | Terminale | recap, journal |
| Curva cumulata | `equity_curve` | Notte/Terminale | pips della settimana/mese |
| Notifica | `notification` | Notte/Terminale | "Take profit raggiunto", "CPI uscito" |
| Banner risultato | `banner` | Terminale | TAKE PROFIT / STOP PRESO |
| Checklist | `checklist` | tutti | piano, regole, errori |
| Catena causa → effetto | `chain` (a mano) / `glow_icon` + `dashed_arrow` | Quaderno / Notte | perché l'oro si muove |
| Barrato → nuovo valore | `strike_swap` | Quaderno | prima/dopo, atteso/uscito |
| Timbro | `stamp` | tutti | verdetti |
| Cerchio, freccia, sottolineato, evidenziatore | `circle`, `arrow`, `dashed_arrow`, `underline`, `marker` | Quaderno | indicare |
| Scrittura a mano | `hand` | Quaderno (poco negli altri) | note, commenti |
| Citazione | `quote` | Quaderno/Notte | mindset |
| Meme a due metà + scossa | `split_meme`, `shake` | tutti | meme "io alle 14:29 / 14:31" |
| Sondaggio | `poll` | Notte | chiusura "sopra o sotto?" |
| Fumetto commento | `comment_cta` | tutti | "commenta GUIDA" |
| Scheda profilo | `follow_card` | Notte | chiusura alternativa a `outro` |

### Regole del mix
- Almeno **5 elementi diversi** del catalogo per video, mai lo stesso protagonista in due scene di fila.
- Prima di scegliere, guarda gli ultimi video fatti (cartelle della sessione o storico Zernio): **non ripetere la stessa sequenza**.
- Il primo fotogramma (t=0) mostra già il gancio in grande, senza fade da nero.
- Ogni scena ha un movimento: tratto che si disegna, scheda che entra, numero che conta, zoom. Niente fermo immagine oltre 2 s.
- I sottotitoli stanno a y=1585 (sotto la grafica); se la scena usa quell'area, spostali (`y=1720`).
- Grafici: candele vere, dai suoi screenshot o dai prezzi trovati sul web. Se illustrative: "esempio didattico".

## 3a. VOCE = SCHERMO (regola fissa)
- **Ogni parola scritta a schermo deve essere detta dalla voce**, e compare nel momento in cui viene detta (`Y.find_word`).
- Scrivi lo script partendo dalle scritte delle scene, poi controlla che non ci sia nessuna scritta che la voce non dice.
- Le uniche eccezioni sono il disclaimer piccolo e il widget del prezzo.
- I nomi dei capitoli accanto alle candeline vanno usati solo se la voce li dice, altrimenti lascia solo le candeline.
- **Sottotitoli** (`Y.captions_pop`) sempre visibili, grandi e chiari per tutto il video, per chi guarda senza audio.
- Si tolgono solo durante la chiusura con i 4 paletti (`Y.cta_four`), dove le scritte animate fanno già da sottotitolo: passa `end=` uguale al tempo della prima parola della chiusura.

## 3b. MOVIMENTO, MUSICA ED EFFETTI (obbligatori: un video fermo è da rifare)
Niente sta fermo. Questi movimenti vengono dai video modello (vedi la libreria):
- **Entrate con rimbalzo**: ogni oggetto va disegnato dentro `Y.sprite(img, fn, t, t0, enter=..., idle=...)`.
  - `enter`: pop, drop, rise, left, right, spin, stamp.
  - `idle`: float, breathe, wobble, sway. Dopo l'entrata l'oggetto galleggia, pulsa o oscilla **sempre**.
- **Testo sfocato → nitido**: `Y.blur_in` (video 7, r601). Testo che si scrive con il cursore: `Y.type_text` (video 2, 4). Numeri che contano: `Y.count_text`, `Y.big_counter`, `Y.number_roll` (video 5).
- **Sfondi vivi**:
  - `Y.dust` (polvere che sale);
  - `Y.light_beams` (fasci di luce, video 1);
  - `Y.light_sweep` (luce diagonale);
  - `Y.pulse_rings` (onde dietro l'oggetto, video 1 e 7);
  - `Y.clock_hands` (lancette che girano);
  - schede in 3D che entrano ruotando con `Y.card_flip_quad` (video 4).
- **Camera**: `Y.camera(img, t, inizio_scena, punches=[...], shakes=[...])` su ogni scena. Spinge sempre piano in avanti e deriva, dà un colpo di zoom sulle parole chiave e una scossa su timbri e numeri forti.
- **Lampi**: `Y.flash` (bianco) e `Y.color_flash` (oro, rosso o verde) sulla parola più forte di ogni scena (video 2).
- **Transizioni**, mai due uguali di fila:
  - `whip` e `whip_v`: strisciate con scia (video 4);
  - `blur_cross` (video 7);
  - `zoom_through`;
  - `circle_wipe`.
- **Sottotitoli**: `Y.captions_pop`. Le parole saltano dentro, la chiave arriva nel riquadro oro che si allarga.
- **Audio** (`suoni.py`, tutto generato da zero, senza copyright):
  - `S.music(...)` crea la base musicale. Mood: tensione (news negative), positivo (recap verdi), calmo (mindset).
  - `S.mix(out, durata, voce=MP3 di Salvatore, musica=..., eventi=[(t,'pop'), ...], music_db=-20)` abbassa la musica sotto la voce (sidechain) e normalizza a −14 LUFS.
  - Ogni comparsa ha il suo effetto:

    | Cosa succede | Effetto |
    |---|---|
    | entrata | pop / pop_hi / bubble |
    | cambio scena | whoosh, swipe, swoosh_up |
    | timbro | stamp |
    | numero forte | boom (+ glitch) |
    | dato giusto, livello | ding / trin / coin |
    | notifica, chip ✕ | alert |
    | scrittura e numeri che contano | click / tick |
    | prima di una rivelazione | riser |

  - In un video da 40 s ci vogliono almeno 60 effetti.
- **Render**: usa `multiprocessing.Pool(4)` per i fotogrammi (vedi esempio in `esempi/cpi_animato.py`): il video muto, poi `S.mix` e l'unione.

## 3c. CALL TO ACTION: sempre i 4 paletti
Ogni video, carosello e didascalia chiude chiedendo di:
1. **SEGUIRE** il profilo;
2. lasciare un **MI PIACE**;
3. **COMMENTARE** con una parola o una domanda legata al video (es. "commenta STRATEGIA", "scrivi SOPRA o SOTTO");
4. **CONDIVIDERE** il video (con chi sta iniziando, con l'amico che fa trading…).

- Le parole cambiano da video a video, ma i 4 paletti ci sono sempre. Nella voce sono l'ultima frase.
- A schermo usa `Y.cta_four(img, t, [t_segui, t_mipiace, t_commenta, t_condividi], 'PAROLA')`: i 4 tempi sono le parole della voce. Effetti sonori: pop, pop_hi, bubble, swoosh_up, più coin sull'ultimo.
- Se c'è spazio, aggiungi "scrivimi in DM per entrare nella community".

## 3d. CHIUSURA FISSA: logo + Telegram
Dopo la call to action con i 4 paletti:
1. `Y.logo_reveal(img, t, t0, W//2, 700, 400)`: il logo di Salvatore (`logo_yardfx.png`, già senza sfondo), non in grande. Entra ruotando con rimbalzo, alone oro e riflesso di luce, poi galleggia.
2. `Y.telegram_cta(img, t, t0 + 1.15, 1150)`: l'aereo di carta di Telegram vola dentro con la scia, poi compaiono "CERCAMI SU TELEGRAM" e @yard_fx come un timbro (su Telegram il nome è yard_fx con il trattino basso; su TikTok e Instagram resta @yard.fx con il punto).

- Effetti sonori: boom, whoosh, trin sul riflesso, whoosh sull'aereo, pop, stamp e coin.
- Allunga la durata di circa 4 s dopo la voce.
- Il logo va anche in piccolo sulla **copertina**, che deve essere diversa dal primo fotogramma e avere **sfondo nero** (regola dell'11/12: sulla griglia di TikTok e Instagram le visualizzazioni si leggono meglio) con la **cornice oro arrotondata** `Y.cover_frame(img)` applicata per ultima (regola del 13/12: sulla griglia i video neri si attaccavano, la cornice li stacca; sta nella fascia 3:4 y 240–1680 che la griglia mostra).
- **Voce (regole del 12/12, dopo il recap 7–11 dicembre):**
  1. Tutto con pronuncia **italiana**: `Y.voice_speechify` manda alla voce le parole del dizionario `Y.PRONUNCE` scritte all'italiana (buy → bai, CPI → cipiì, PPI → pipiì, H1 → àcca uno…). Le **sigle** si scrivono come una parola sola con l'accento sull'ultima lettera, così la voce le dice di seguito e veloci: mai lettere separate da spazi o virgole, le scandisce a rallentatore (errore dell'anteprima del 14/12), mentre a schermo resta la parola vera. Ogni parola nuova che suona inglese o storpiata va aggiunta al dizionario prima di generare.
     - **Regola del 22/12 (Salvatore):** prima di generare la voce, rileggi lo script e fai la lista delle parole a rischio (inglesi, sigle, numeri, nomi, parole a fine frase). Se non sei sicuro di come le dice, **chiedi a Salvatore** o mandagli una prova breve con le varianti numerate e fai scegliere lui. Errori già visti: «trade» detto «treìd» con l'accento sulla i (si scrive «treid» nel dizionario: confermato da Salvatore con la prova n. 5); «favore» a fine frase detto «favor» (la «e» finale bassa veniva tagliata dall'accorciamento delle pause). «buy» detto «bei» in «la regola del buy» (26/12): nel dizionario ora è «bài» con l'accento, scelto da Salvatore con la prova n. 2. «RSI» detto «RSEI» (26/12): nel dizionario va scritto a lettere separate «èrre èsse ì», mai tutto attaccato. Vale per tutte le sigle.
     - **Script lunghi (26/12):** Speechify accetta al massimo 2000 caratteri per richiesta; `voice_speechify` ora divide da sola i paragrafi in gruppi e unisce le voci con 0,5 s di pausa (poi `trim.py` la accorcia come le altre).
     - **Rimando al profilo (26/12):** nei video riepilogo si dice che è un «riepilogo veloce» e si chiude rimandando al profilo per il video completo. Le «storie in evidenza» esistono solo su Instagram: vanno nella frase finale solo-Instagram (dopo «scrivimi in privato»), mai nella parte che esce anche su TikTok.
     - **Accorciamento pause (`trim.py` del kit, si lancia dalla cartella del video):** soglia del silenzio −45 dB e almeno 0,22 s tenuti dopo ogni parola, così le «e» e «o» finali non spariscono. Si lancia con `python3 /home/user/bot-telegram/contenuti/yardfx_video/trim.py`.
     - **Velocità (22/12, Salvatore):** né troppo veloce né troppo lenta: montaggio coinvolgente e dinamico, ma la voce deve restare chiara per chi sta imparando. Standard per tutti i video: `trim.py` con voce accelerata del 4% (non più 8%) e pause fino a ~0,37 s. Le scene cambiano spesso, ma ogni scritta importante resta a schermo abbastanza da leggerla. Durata libera (22/12, Salvatore): meglio un video più lungo che togliere cose importanti. La storia Instagram va messa SEMPRE (vedi «STORIA INSTAGRAM» al punto 5): se il video supera i 59 s si usa il video Instagram tagliato a 59 s con `Y.story_video()`, perché Instagram RIFIUTA intere le storie più lunghe caricate da Zernio (29/12: storia delle 13 strategie, 133 s, rifiutata).
  2. **Stesso ritmo e stesso volume dall'inizio alla fine**: `voice_speechify` fa UNA SOLA richiesta per tutto lo script (niente pezzi generati a parte, niente velocità ritoccate paragrafo per paragrafo: facevano parti più lente e parti più veloci) e porta il volume a -16 LUFS con un compressore leggero. Dopo, solo `trim.py`: accorcia le pause e accelera tutto della stessa quantità (TEMPO 1.04 dal 22/12).
  3. **Finale TikTok diverso da Instagram**: la frase solo per Instagram («o clicca il link in bio») va in un **paragrafo a parte** dello script e la voce TikTok si taglia con `Y.cut_voice(mp3, words, indice_ultima_parola_tiktok, out)`, che taglia a metà della pausa con dissolvenza. Mai tagliare subito dopo la fine dell'ultima parola: si sente l'inizio della frase dopo (errore del recap del 12/12).
  4. Prima di montare ascolta i punti a rischio: inizio e fine di ogni paragrafo e l'ultimo secondo della versione TikTok.
- Chiusura (dall'11/12): dopo i 4 paletti, su TikTok «se vuoi più informazioni, scrivimi in privato»; su Instagram «scrivimi in privato o clicca il link in bio».
- **Candeline dei capitoli**: non metterle, a meno che abbiano un senso preciso detto dalla voce (es. numero della puntata).
- Esempio completo: `esempi/strategia1_rsi.py`.

## 3d-bis. LOGO SU FONDO CHIARO (regola fissa dal 21/11)
Su bianco, carta o poster il logo argento/oro da solo non si legge: va nel medaglione scuro con anello oro. `Y.logo_reveal` lo fa da solo quando lo sfondo sotto è chiaro; per le copertine `Y.logo_badge(img, cx, cy, size)`; per caroselli/HTML/immagini il file `logo_yardfx_badge.png`.

## 3e. VERSIONE TIKTOK (senza la parola Telegram)
TikTok blocca i post che portano fuori dall'app: il 12/11 un carosello è stato rimosso. Per questo:
- **Su TikTok** non compare mai la parola "Telegram" né "cercami su…":
  - nella descrizione togli la riga di Telegram;
  - nel finale del video usa `Y.telegram_cta(img, t, t0, 1150, line='')`: solo l'icona dell'aereo di carta e @yard_fx;
  - nelle slide resta solo l'icona e @yard_fx.
- **Su Instagram** resta la versione completa con "CERCAMI SU TELEGRAM".
- Fai due render del video (o solo del finale), poi in Zernio passa `customMedia` e `tiktokSettings.description` diversi sulla piattaforma tiktok.

## 3e-bis. CHIAREZZA (regola fissa dal 18/11)
Quello che dice la voce e quello che è scritto a schermo deve permettere a un principiante di aprire il grafico e provarlo subito. Termini tecnici giusti spiegati in parole semplici; nelle strategie: time frame della direzione e dell'entrata, condizione esatta di entrata (tocco, chiusura, rifiuto con lo spike), BUY e SELL con i loro stop loss e take profit, quando non operare. Mai frasi vaghe. Strategie di circa 50-65 secondi. Dettagli in `../GUIDA_STILE_YARDFX.md`.

## 3f. STRATEGIE: acquisto E vendita spiegati, trappola E come evitarla (regola fissa dal 18/11)
Molti principianti non capiscono "per vendere, il contrario". Per questo, in ogni video o carosello di strategia:
- **Spiega entrambi i sensi, uno per uno**: "Per comprare: … stop … obiettivo …" e poi "Per vendere: … stop … obiettivo …". Mai solo "per vendere, il contrario".
  - A schermo: due blocchi distinti (es. riquadro verde ACQUISTO e riquadro rosso VENDITA), ognuno con le sue condizioni, comparsi sulle parole della voce. Se possibile mostra un esempio sul grafico per tutte e due le direzioni.
- **La trappola non basta mostrarla: spiega come evitarla.** Dopo il timbro TRAPPOLA serve una frase "Come evitarla: …" con una regola pratica (es. "aspetta la chiusura della candela", "opera solo nella direzione di H1"), a schermo con una spunta verde o un timbro EVITALA.
- Lo script può arrivare a 35-40 secondi per fare spazio a questi due punti.

## 4. Ricette per formato (mondi in ordine)
| Formato | Sequenza dei mondi | Elementi suggeriti | Durata |
|---|---|---|---|
| Notizia / dato macro | Notte → Terminale → Quaderno → Notte | orario luminoso + timeline; calendario in prospettiva + lente + chip; catena del perché + timbro; poll o outro | 30-40 s |
| Reazione al dato | Notte → Terminale → Quaderno → Notte | number_roll del dato uscito; strike atteso → uscito + chip; grafico ricostruito con freccia e banner; cosa guardare adesso | 25-35 s |
| Anteprima settimana | Notte → Terminale → Notte | timeline/week_strip; ui_card dei dati della settimana; grafico con livelli; follow_card | 25-30 s |
| Recap / journal | Notte → Terminale → Quaderno → Notte | big_counter pips; trade_card (stop compresi) + notification; equity_curve; lezione in checklist o quote | 35-45 s |
| Strategia base / lezione | Quaderno → Terminale → Notte | serif_heading numerati; phone con grafico + zone; dial del rischio; checklist; regola ACQUISTO e regola VENDITA in due blocchi; TRAPPOLA + COME EVITARLA (sezione 3f) | 35-60 s |
| Mindset | Quaderno (o crema) → Notte | quote; strike_swap; checklist; gold_candle in chiusura; `music_pad` | 10-15 s |
| Meme | split_meme + shake | stamp, scrittura a mano, grafico che crolla; `music_pad` | 8-12 s |
| Carosello (slide 1080x1350) | alterna Quaderno e Notte, slide dati in Terminale | stessi elementi, candeline = numero della slide, comment_cta sull'ultima | 6 slide |

## 3g. VARIARE: musica, mondi, elementi (regola fissa dal 18/11)
Lo stile attuale piace a Salvatore: non va stravolto. Ogni tanto, senza forzare, cambia qualcosina:
- rileggi la libreria (https://claude.ai/artifact/6yztDxv7dCxcrsRM5jqtHc) e la tabella della sezione 6;
- **musica**: ruotala ogni tanto. Ci sono 5 basi:
  - `S.music(..., mood='tensione' | 'positivo' | 'calmo')`: trap;
  - `S.music_cinematic(out, dur)`: lenta e scura, per ganci drammatici, mindset e serie;
  - `S.music_minimal(out, dur)`: pad e tic regolare, per spiegoni con tanti numeri;
  - ATTENZIONE (22/12, Salvatore): `S.music`, `music_cinematic`, `music_minimal`, `music_deep`, `music_lofi`, `music_synth`, `music_clock` e `music_keys` usano gli STESSI strumenti (pad, arpeggio, batteria trap) e all'orecchio sembrano sempre la stessa musica. Su TikTok la musica va cambiata spesso: alterna soprattutto i 4 generi con strumenti diversi:
    - `S.music_carillon(out, dur)`: valzer 3/4 con carillon, sonagli e contrabbasso pizzicato (Natale, mindset leggeri, meme);
    - `S.music_guitar(out, dur)`: chitarra acustica pennata con basso e cajón (mindset, journal, storie personali);
    - `S.music_chip(out, dur)`: 8-bit da videogioco (meme, quiz, «fuffa vs realtà» leggeri);
    - `S.music_swing(out, dur)`: jazz swing con contrabbasso walking e spazzole (spiegoni, recap, analisi);
    - `S.music_dembow(out, dur)`: latino/reggaeton con chitarra pizzicata a riff (meme, recap positivi, video veloci);
    - `S.music_piano(out, dur)`: piano ballad con piano elettrico, quasi senza batteria (storie personali, errori, fine anno);
    - `S.music_pizzicato(out, dur)`: archi pizzicati «investigativi» con timpano (fuffa vs realtà, miti, quiz);
  - si ascoltano tutte nella sezione «Musiche» della libreria video;
  - VOLUME (22/12, Salvatore): la musica era troppo alta. `S.mix` ora ha `music_db=-20` (prima −17), anche negli esempi; la voce resta com'è. Non alzarla oltre −20;
  - non usare la stessa base in due video di fila e scrivi nel docstring del `make.py` quale hai usato.
- **elementi**: ogni tanto uno sfondo, una freccia, un'animazione o un suono preso dalla libreria;
- prendi spunto, non copiare: dai video di riferimento si prende il *come* (animazione, ritmo, suono, tipo di grafico), mai colori, font o grafiche.

## 5. Controllo e render

**STORIA INSTAGRAM (regola fissa dal 29/12, Salvatore: «deve essere sempre tutto funzionante perché non potrò sempre controllare io»).** Ogni post ha SEMPRE la storia Instagram. Instagram rifiuta per intero le storie video più lunghe di 60 s caricate da Zernio (non le taglia). Quindi, prima di caricare su Zernio:
1. `storia = Y.story_video('yardfx_..._instagram.mp4')`: se il video dura al massimo 59 s restituisce lo stesso file, altrimenti crea `..._storia59.mp4` (primi 59 s). Va bene che si tagli il finale: l'importante è che la storia esca.
2. Nel post la voce instagram con `contentType: story` usa come `customMedia` il file restituito da `story_video` (il Reel resta il video intero).
3. Dopo l'orario di uscita controlla il post con `posts_get_post`: se una piattaforma è `failed`, sistemala subito (per la storia: rifai il taglio e crea un post solo storia) e avvisa Salvatore.

1. Guarda `Y.contact_sheet` con un fotogramma per scena, più t=0 e la chiusura. Correggi testi sovrapposti, tagliati o in conflitto con i sottotitoli.
2. Fai il render con `Y.render(frame, durata_voce + 2.5, 'voce.mp3', 'video.mp4')`. Per mindset e meme usa `Y.music_pad(durata, 'base.m4a')` come audio.
3. Fai la copertina 1080x1920 con sfondo nero e le scritte nella fascia centrale, poi applica per ultima `Y.cover_frame(img)` (cornice oro).
4. Manda tutti i file in chat e pubblica con Zernio, come chiede il prompt.

## 6. Libreria delle tecniche (studio del 18/11/2026, 7 video di riferimento)
Schede complete con i fotogrammi nella libreria artifact. Qui: cosa c'è nel kit e quando usarlo.

| Funzione | Cosa fa | Quando usarla | Suoni consigliati |
|---|---|---|---|
| `poster_bg(t, dark=False)` | 4° mondo POSTER: carta bianca con grana, codice a barre, righelli, archi sottili | ganci, mindset, serie; alternalo ai 3 mondi | `music_cinematic`, whoosh lenti |
| `word_stack(img, parts, cx, y, t)` | pila di parole: piccola sopra, ENORME sotto, da sfocata a nitida | una frase forte per scena | pop sulla parola grande |
| `red_silhouette_bg(t)` | nero con griglia rossa che pulsa | il momento del «problema» («ma perdono») | boom basso, glitch |
| `letter_rise(img, s, xy, size, col, t, t0)` | lettere che salgono una alla volta | frasi chiave, al posto del pop | swoosh_up |
| `trade_hud(img, side, r_now, t, t0, closed=False)` | barra «TRADE IN CORSO · BUY» con cursore STOP→TP e R che contano | esempi didattici, journal di un trade | tick mentre sale, ding al TP |
| `confetti(img, t, t0, cx, cy)` | pioggia di monete/coriandoli | take profit, record della settimana | coin + boom |
| `tag_pointer(d, s, target, label_xy, prog)` | pillola con linea guida che tocca un punto | anatomia candela, ultimo minimo, zona | click |
| `number_badge(d, n, xy, prog)` | numero cerchiato 1-2-3 | punti sul grafico, passi di una regola | pop_hi |
| `scenario_paths(d, start, paths, t, t0)` | 3 frecce tratteggiate: sopra / laterale / sotto con livelli | anteprima, news, «cosa guardare» | swipe per ognuna |
| `h_bars(d, items, box, t, t0)` | barre orizzontali di confronto | posizionamento, chi è più forte | swoosh |
| `waterfall(d, steps, box, t, t0, unit='pips')` | grafico a cascata che si costruisce | recap: pips giorno per giorno → totale | bubble per barra, coin sul totale |
| `waffle(d, filled, box, t, t0, label=...)` | griglia 10x10 che si riempie | probabilità, «7 trade su 11» | tick veloci |
| `hero_dot(img, xy, t, beam_to)` + `hop(p0, p1, prog)` | pallino dorato protagonista che salta e illumina | metafore semplici (livelli, scelta giusta) — NON è una mascotte | pop a ogni salto |
| `S.music_cinematic(out, dur)` / `S.music_minimal(out, dur)` | due basi nuove | vedi sezione 3g | — |

Altre idee annotate (da usare quando servono):
- **Pillola-regola in alto** (rif. C): mentre il grafico avanza, in alto cambia la regola del momento («MASSIMI PIÙ BASSI», «STOP SOTTO IL MINIMO»). Fai: `key_box` in alto nel mondo Terminale.
- **Riassunto in due righe** (rif. F): chiudi la spiegazione con due righe bianco/oro («Il corpo: chi ha vinto. / Le ombre: chi ci ha provato.»).
- **Frase-firma finale** (rif. E): prima della CTA una frase breve che resta («Il contesto orienta. Il prezzo conferma.»).
- **Teaser della prossima puntata** (rif. G): nelle serie, dopo la CTA, «Prossimo video: …» con freccia, prima del logo.
- **Alternanza crema/nero a ogni concetto** (rif. G): per i video lunghi con molti numeri.

### Studio del 21/11/2026 (4 video: formato «dossier», metafore fisiche, notizia in 5 giorni, cicli di mercato)
La lezione più utile: **spiegare un livello con un oggetto** (asse, diga, molla) invece che solo con un grafico: chi inizia capisce al volo.

| Funzione | Cosa fa | Quando usarla | Suoni consigliati |
|---|---|---|---|
| `sunburst_bg(t, col, col2)` | sfondo a raggi che ruotano (oro scuro; blu con `col=(20,50,120), col2=(8,18,50)`) | il numero del giorno, la CTA community a metà video | boom sul numero |
| `masthead(d, 'Dossier Oro', 'MINIMO 3.515', dark)` | testata da giornale con un dato a destra che cambia con la voce | news, anteprime, «dossier» del giorno (il dato va detto dalla voce) | click a ogni cambio |
| `chapter_tabs(d, 3, attivo)` | caselle 1-2-3 in alto, quella in corso rossa | «tre motivi», «tre cose da guardare» | pop |
| `level_plank(img, t, t_break, '3.515')` | moneta ORO su un'asse con due gambe = il livello che regge; a `t_break` l'asse si spezza e la moneta cade | supporti, «il minimo tiene / cede» | click, poi glitch + boom |
| `level_dam(img, t, '3.500', water, t_crack)` | diga = livello, l'acqua che preme = chi vende; crepe a `t_crack` | supporto forte sotto pressione | riser, crack (glitch) |
| `spring_coin(img, t, t0)` | moneta su una molla che si carica e salta | rimbalzo possibile sul supporto | swoosh_up al salto |
| `tear_wipe(prima, dopo, prog)` | transizione carta strappata rossa | apertura di una notizia, cambio di capitolo | swipe + glitch leggero |
| `letter_tiles(img, 'MOSSA', t, t0)` | parola in tessere che si girano una alla volta | parola chiave della CTA, titoli | tick per tessera |
| `day_pills(d, ['LUN',…], y, attivo, giorni_rossi)` | fila dei giorni, quello di cui parla la voce in oro, quelli passati in rosso | anteprime, recap, «il minimo tiene da 5 giorni» | tick |
| `drawdown_chart(img, prezzi, box, prog, '-50%', 'RECUPERO: 7 ANNI')` | linea del prezzo con area rossa del calo dal massimo e risalita | rischio, drawdown, storia dei crolli | riser, ding al recupero |

Altre idee annotate: palloncino ORO tenuto giù dai pesi (dollaro, rendimenti); calamita per una correlazione (Nasdaq); due palline legate che si staccano (correlazione rotta, timbro NO); saracinesca del mercato che chiude/riapre nel weekend; anno gigante sopra il grafico di un crollo; colonne di spunte per confrontare periodi; riepilogo finale a tessere («5 giorni · 5 allarmi»).

### Studio del 2/12/2026 (riferimento L: spiegone «un solo grafico» sul Fair Value Gap)
La lezione più utile: **un unico grafico resta in scena per tutto il video** e la camera si sposta sulle parti che la voce nomina (invece di cambiare scena a ogni frase). Ideale per strategie e figure (FVG, doppio minimo, Fibonacci). Ricordare la ZONA SICURA (x 110-900).

| Funzione | Cosa fa | Quando usarla | Suoni consigliati |
|---|---|---|---|
| `headline_build(img, [(testo, t0, colore), ...], t)` | titolo in maiuscolo in alto a sinistra che si costruisce con la voce, parola chiave colorata, lineetta oro sopra | spiegoni su un solo grafico (insieme ai sottotitoli, non al loro posto) | tick leggero a ogni pezzo |
| `hatched_zone(img, box, prog, col, 'ZONA')` | zona trasparente con righe oblique, bordi tratteggiati ed etichetta | FVG, zona di Fibonacci, zona di domanda/offerta | swoosh_up all'apertura |
| `pill(d, 'IMPULSO', xy, col)` | pillola al neon solo bordo | etichette leggere su candele e livelli (FORTE, CONFERMA) | pop_hi |
| `summary_arrows(img, [('ZONA','DOVE GUARDARE',t0,col), ...], t)` | riepilogo finale a schede «A → B» | chiusura di uno spiegone: la regola in 2 righe | swipe + ding |
| `zoom_to(img, box, prog)` | la camera si avvicina a una parte dello stesso grafico | per «guarda queste tre candele», «qui c'è la zona» | whoosh corto |

Altre idee annotate: due finali alternativi sullo stesso grafico (rispetta la zona e riparte in verde «CONFERMA» / la attraversa in rosso «LA ZONA NON VALE PIÙ»); linee «MAX 1» e «MIN 3» con un «?» che misura il vuoto; finale che torna al primo fotogramma (loop) prima della nostra chiusura fissa.
