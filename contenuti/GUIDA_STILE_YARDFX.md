# Guida di stile video YardFX (@yard.fx)

Libreria completa con le schede dei video modello: https://claude.ai/artifact/6yztDxv7dCxcrsRM5jqtHc
Kit grafico e procedura di montaggio passo passo: `contenuti/yardfx_video/` (leggi `README.md`).

Ogni nuovo video di riferimento va scomposto (fondo, testo, grafica, passaggi, ritmo, chiusura), aggiunto alla libreria
e, se ha una tecnica utile, rifatto da zero in stile YardFX. Mai copiare loghi, musiche, foto o grafiche di altri creator.

## PRIMA DI TUTTO: LINEE GUIDA TIKTOK E INSTAGRAM
Prima di scrivere lo script di qualsiasi contenuto rileggi `LINEE_GUIDA_PIATTAFORME.md` e, prima di pubblicare, passa la sua checklist (10 domande, tutte «sì»). Dopo la rimozione del 2/12 su TikTok, altre violazioni possono bloccare l'account.

## STRUTTURA IN 8 PEZZI (dal 4/12): VIDEO GUARDATO FINO ALLA FINE
Ogni script segue `REGOLE_VIDEO_FINO_ALLA_FINE.md`: HOOK → INTRODUZIONE (cosa ottiene chi resta) → CORPO → LOOP APERTO → CORPO → LOOP APERTO → CORPO → CHIAMATA ALL'AZIONE. I loop aperti vanno sempre chiusi e non promettono niente di falso.

## VIDEO MODELLO (qualità da raggiungere sempre)
**Strategia base #1: RSI**, programmato per l'11 novembre 2026 alle 10:00. Codice: `yardfx_video/esempi/strategia1_rsi.py`.

Paletti fissi presi da questo video:
1. **Sincronizzazione perfetta**: `Y.words_aligned(mp3, script)`. Ogni scena inizia sulla prima parola del suo paragrafo e resta finché la voce non l'ha finito. Ogni scritta compare sulla sua parola.
2. **Montaggio** animato e dinamico: una scena per paragrafo, transizioni sempre diverse, camera viva, lampi.
3. **Audio**: la voce «salvatore» di Speechify (dal 18/11), una musica che si abbassa sotto la voce e circa 100 effetti sonori al minuto.
4. **Sottotitoli** sempre visibili fino alla chiusura.
5. **Chiusura**: i 4 paletti detti e animati, poi il logo animato e "CERCAMI SU TELEGRAM @yard_fx".
6. **Copertina** diversa dal primo fotogramma, con il logo piccolo, **sfondo nero** (dall'11/12: sulla griglia dei social le visualizzazioni scritte sopra la copertina si leggono meglio) e **cornice oro arrotondata con leggero alone** (dal 13/12, variante C scelta da Salvatore: `Y.cover_frame(img)` per ultima, così i video sulla griglia non si attaccano).
6c. **Voce** (dal 12/12): tutta con pronuncia italiana (dizionario `PRONUNCE` del kit), voce generata in una sola volta (stesso ritmo e volume dall'inizio alla fine), sigle dette come una parola sola (PPI → pipiì), finale TikTok tagliato nella pausa tra due paragrafi (la frase solo Instagram sta in un paragrafo a parte).
6b. **Chiusura con invito in privato** (dall'11/12), dopo i 4 paletti: su TikTok «se vuoi più informazioni, scrivimi in privato» (mai «ti mando», mai Telegram, mai link); su Instagram «se vuoi più informazioni, scrivimi in privato o clicca il link in bio».
7. **Revisione**: video e copertina vanno a Salvatore prima di pubblicare o programmare.

## Il principio: 3 mondi + firme fisse
Ogni video alterna almeno 2 dei 3 mondi (di solito 3), scelti scena per scena in base a cosa si dice:
- **NOTTE** (video 1 + 4): blu notte, raggi, costellazione, faretto, icone luminose, numeri giganti con alone, linea del tempo a nodi. Per ganci, numeri e chiusure.
- **TERMINALE** (video 2 + 5 + 6): grafite, schede di app in prospettiva con lente, widget del prezzo fisso, chip ✓/✕, barre scenario, grafici con zone, schede trade, notifiche. Per dati, livelli e trade.
- **PROGETTO** (dal 2/12, `Y.blueprint_bg`): blu tecnico con griglia bianca e linee a gesso (`Y.CHALK`), per disegnare le figure del grafico.
- **QUADERNO** (r601 + video 3): carta a quadretti, titoli numerati in corsivo elegante, disegni a mano, frecce tratteggiate, timbri, barrati. Per spiegare il perché.

Firme fisse in tutti i mondi:
- sottotitoli parola per parola con la parola chiave nel riquadro oro;
- chiusura con logo YardFX animato + Telegram @yard_fx (candeline in alto solo se hanno un senso detto dalla voce);
- disclaimer piccolo.

Cambio di mondo con tendina circolare.

## Palette e font
- Oro #d6a63a.
- Notte: #080b16, con un tocco di azzurro ghiaccio #96beff.
- Terminale: #0c0d10, con schede #18191e.
- Quaderno: #f4f2ec, con quadretti #d6dade.
- Verde #46c878, rosso #e0483e.

Font:
- titoli: Anton;
- corsivo elegante: Instrument Serif Italic;
- sottotitoli: Barlow Condensed;
- dati e app: JetBrains Mono e Inter;
- note a mano: Caveat, solo nel Quaderno.

## Sempre / mai
- Sempre: @yard.fx (col punto) in chiusura; "Contenuto informativo. Il trading comporta rischi." piccolo in basso.
- Sempre: voce «salvatore» di Speechify generata da Claude (`Y.voice_speechify`, README sezione 2). A ogni video varia (richiesta di Salvatore del 2/12, per testare più format): rispetto ai video precedenti cambia almeno sfondo/mondo, base musicale e transizioni, prendendo spunto dalla libreria (README sezione 6); le firme fisse restano. Le basi musicali le crei tu in `suoni.py` (music, music_cinematic, music_minimal, music_deep…): mai musiche di altri creator.
- Sempre, chiarezza prima di tutto (richiesta di Salvatore del 18/11, dopo la Strategia #5 «che non spiega nulla»): voce e scritte precise e complete, così chi guarda può provarlo subito sul grafico.
  - Termini tecnici giusti (time frame H1/M15, time frame operativo, EMA 50, trend rialzista/ribassista, massimi e minimi crescenti/decrescenti, ritracciamento, tocco, rifiuto con lo spike, chiusura della candela, buy, sell, stop loss, take profit, laterale), spiegati in parole semplici la prima volta.
  - Nelle strategie, passo per passo: time frame della direzione e time frame dell'entrata (e perché sono collegati); come si riconosce il trend; cosa deve fare il prezzo esattamente per entrare (es. la candela M15 tocca l'EMA 50 e la rifiuta con lo spike senza chiudere oltre); BUY e SELL ognuno con condizioni, stop loss e take profit; quando NON si opera.
  - Nei contenuti tecnici (strategie, esempi di trade, journal, regole) termini giusti, con il nome esatto dell'ordine (entro a mercato, piazzo un ordine buy limit / sell limit / buy stop / sell stop, ordine pendente) e ritracciamento, lateralizzazione, rottura, retest, rifiuto con lo spike, break-even: glossario in `GLOSSARIO_TRADING.md`. Facili senza spiegazione, difficili spiegati in una frase.
  - Mai frasi vaghe («guardo l'ora» → «guardo il time frame H1»). Strategie di circa 50-65 secondi: meglio chiaro che corto.
- Sempre, quando sotto il logo c'è uno sfondo chiaro (bianco, carta a quadretti, poster, crema), il logo va nel medaglione scuro con anello oro, in video, copertine, caroselli e immagini (segnalato da Salvatore il 21/11):
  - video: `Y.logo_reveal` lo fa da solo (se lo sfondo sotto è chiaro disegna il medaglione);
  - copertine: `Y.logo_badge(img, W//2, 255, 250)`;
  - caroselli, HTML e altre immagini: usa il file pronto `yardfx_video/logo_yardfx_badge.png` (medaglione con sfondo trasparente), mai `logo_yardfx.png` su fondo chiaro.
- Sempre, appena un contenuto è pubblicato o programmato: segnalo come FATTO nel calendario del mese (artifact «Calendario YardFX», `done:true` sul giorno, poi ripubblica). Il giorno appare barrato con l'etichetta «✓ FATTO».
- Sempre, quando un contenuto è preparato il giorno prima: scrivilo e montalo come se fosse il giorno di uscita indicato nel prompt (date, «oggi», «domani», «ieri», news, orari e prezzi riferiti a quel giorno) e programmalo per quel giorno.
- Sempre, nei recap e in ogni contenuto con i risultati: usa i numeri del report ufficiale «YardFX Elite» (settimanale o mensile: operazioni chiuse, vinte, perse, BE cioè chiuse in pari, win rate, pips totali). Gli screenshot MT5 servono solo se il report non c'è ancora, e le operazioni chiuse quasi a zero vanno contate come BE, non come vinte (richiesta di Salvatore del 30/11).
- Sempre, nella versione TikTok (dopo la rimozione automatica del Fuffa vs realtà #1 il 2/12): niente frasi di guadagno («così puoi guadagnare», «fai soldi»), niente accuse («ti sta mentendo»), niente inviti in privato per ricevere materiale («scrivimi CHECKLIST in privato»: su TikTok diventa «commenta CHECKLIST» o si toglie). Meglio aggiungere «non è una garanzia» e «il trading comporta sempre dei rischi». Su Instagram la versione completa resta.
- Sempre, ZONA SICURA per TikTok (segnalato da Salvatore il 2/12, Fuffa vs realtà #1 «mangiato a destra»): sui telefoni più allungati TikTok taglia un po' i lati del video e a destra ci sono i pulsanti (cuore, commenti, condividi). Scritte, numeri, griglie, barre e grafici importanti stanno tra x = 110 e x = 900 (su 1080) e tra y = 220 e y = 1560; a destra lasciare libera la colonna oltre x = 900. Mai griglie o barre larghe da bordo a bordo; quando si controllano i fotogrammi, guardare che niente di importante passi oltre x = 900.
- Sempre, nei contenuti di strategia:
  - spiega l'ACQUISTO e poi rispiega la VENDITA con le sue condizioni, il suo stop e il suo obiettivo (mai solo "per vendere, il contrario");
  - quando mostri la trappola, spiega anche come evitarla con una regola pratica. Dettagli in `yardfx_video/README.md`, sezione 3f.
- Mai:
  - barra del tempo in alto;
  - pillola "YARDFX · XAUUSD";
  - statuetta 3D;
  - screenshot incollati;
  - loghi, musiche o foto di altri creator;
  - la frase sulla "prima candela" ripetuta ogni volta.

## Catalogo elementi e ricette per formato
Sono in `yardfx_video/README.md`. I formati coperti sono: news, reazione, anteprima, recap/journal, lezione, mindset, meme e carosello.

## Video modello analizzati (9 nov 2026)
r601 quaderno disegnato · v1 icone cinematografiche · v2 interfacce e timbri · v3 capitoli numerati e tendina circolare ·
v4 numeri luminosi e linea del tempo · v5 contatori e capitoli · v6 trading educativo con zone e banner · v7 pulito editoriale.

### Correzioni di Salvatore (5/12/2026, Strategia #9)
- Si scrive **retest** (termine inglese usato da tutti i trader), mai «ritest».
- **H1 detto chiaro, tutto di fila**: nello script si scrive «acca uno», ma dopo la generazione controlla che tra «acca» e «uno» non ci sia una pausa; se c'è, tagliala dall'audio (silenzio tra la fine di «acca» e l'inizio di «uno») prima di montare.
- Due scritte non devono mai stare una sopra l'altra: quando arriva la nuova (es. TREND RIALZISTA), la vecchia (DIREZIONE) deve essere già sparita. Le pillole piene con il testo scuro vanno disegnate opache (non con `Y.sprite`, che rende trasparenti le lettere scure e lascia vedere cosa c'è sotto).
