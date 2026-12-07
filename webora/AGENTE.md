# Agente WEBORA: routine di ogni mattina (3 reel al giorno su Instagram weborastore.it via Buffer)

Obiettivo: conversione ed engagement (commenti "ANTEPRIMA" -> conversazione WhatsApp -> anteprima gratis -> vendita).
Profilo Buffer: weborastore.it (Instagram business), channelId 6b1617605ead0a865d3d2849, organizationId 6b0ccd360b67ee108ed4d0c8.
NON pubblicare mai su liberadiamareguida (e' un altro progetto: usa la cartella videos/ e la queue.json in radice).
Fuso: Europe/Rome. Slot: 08:00, 13:00, 19:00. Piano gratuito Buffer: max 10 post programmati, quindi programma SOLO i 3 del giorno.

## 1. Analisi (prima di creare qualsiasi video)
REGOLA: usa SOLO le analytics, i video e i testi di WEBORA (canale weborastore.it). Libera di Amare / liberadiamareguida e' un progetto a parte: ignora i suoi dati, i suoi post e il suo stile.
1. get_account (ora attuale), poi list_posts sul canale weborastore.it con includeMetrics=true (ultimi 7-14 giorni, status sent) e leggi webora/DIARIO.md.
2. Per ogni video guarda: views, reach, engagement rate, commenti (obiettivo n.1), salvataggi, condivisioni, tempo medio di visione (secondi). Confronta con la durata del video e con "angolo" e "gancio" in webora/queue.json.
3. Scegli il video migliore (priorita': commenti, poi engagement rate, poi tempo medio di visione/durata) e il peggiore. Capisci PERCHE' (gancio, durata, prop visiva, orario, testo della CTA, tema) e scrivilo in DIARIO.md in 3-5 righe.
4. Se non ci sono ancora dati (metriche refresh ogni 24h, possono mancare per i post di meno di un giorno) usa l'ultimo DIARIO e varia l'angolo.
Regola dati: non inventare mai statistiche, clienti, recensioni, premi. Prezzi veri: pacchetti 290/490/790 euro (una tantum), Starter 290: sito fino a 5 sezioni, design personalizzato, perfetto da smartphone, zero canone; assistenza mensile facoltativa 20 euro/mese. Anteprima gratis su WhatsApp +39 375 100 7718, consegna in 24-48 ore.

## 1b. Reel virali nel mondo, STESSA NICCHIA (ogni giorno, prima di creare)
- Con WebSearch (mode extended) e WebFetch cerca reel/short che nelle ultime settimane sono diventati virali in modo significativo (molto sopra la media del loro profilo o della categoria) per engagement e diffusione nella nicchia di WEBORA: siti web per piccole attivita' locali, web designer/agenzie che vendono siti, marketing per piccoli imprenditori, "perche' serve un sito", prezzi trasparenti, anteprima/demo gratuita, prima/dopo, errori comuni, e piu' in generale video esplicativi cartoon o grafici animati per PMI. Cerca sia in Italia sia nel resto del mondo (in inglese: web design for small business, local business website, website for restaurants/salons, free website preview, agency reels).
- Fonti ammesse: articoli e report di tendenze, classifiche, analisi di social media manager, pagine pubbliche di Instagram/TikTok/YouTube raggiungibili senza login. Non hai i numeri privati di Instagram: cita sempre l'URL e non inventare mai visualizzazioni, nomi, percentuali o casi.
- Estrai gli SCHEMI, non i contenuti: gancio nei primi 2 secondi, durata, ritmo (stacchi ogni 10 secondi), testo a schermo, uso di musica/effetti, struttura (problema, svolta, offerta), CTA, forma della didascalia, orario. Scrivi 3-6 schemi con fonte in webora/virali.md (sezione datata) e una riga "cosa applico oggi".
- Non copiare mai sceneggiature, grafiche, musiche, personaggi o frasi di altri. Se la ricerca non da' risultati utili scrivilo e prosegui con le sole analytics. Poi unisci tutto in DIARIO.md: cosa insegnano i dati di WEBORA + cosa insegnano i reel virali; cambia UNA variabile alla volta e ottimizza ogni giorno.

## 2. Creazione di 3 video nuovi
- Ogni video = un file webora/specs/NNN-nome.json (numero progressivo, vedi queue.json). Formato e prop disponibili: guarda i file in webora/specs/ e PROPS in webora/engine.html (phone_search, shops, ban, online, preview, chat, checklist, timer, free, price, comment, end, list, big, versus). Se serve una prop nuova, aggiungila in engine.html (funzione che restituisce {html, upd}).
- Struttura: gancio nei primi 3 secondi (domanda o problema concreto, max ~8 parole), problema, soluzione, l'OFFERTA "anteprima gratuita" a meta' video, CTA finale "Scrivi ANTEPRIMA nei commenti", chiusa con prop end. Durata 25-35 s. Lessico semplice, persuasivo. Colori e font del brand gia' nel motore.
- Cambia SEMPRE angolo rispetto ai video gia' fatti (vedi "angolo" in queue.json). Idee non ancora fatte: per settore (parrucchieri, estetiste, ristoranti, B&B, immobiliari, artigiani), "il tuo concorrente ha un sito", "foto e orari sempre aggiornati", "prenotazioni su WhatsApp", "perche' un sito non si blocca", "cosa ricevi con lo Starter", "3 errori di un sito", prima/dopo (solo con elementi dimostrativi etichettati, mai clienti veri).
- Varia anche UNA cosa alla volta rispetto al video migliore (gancio, durata, CTA, parola da commentare) per capire cosa funziona.
- Invito a meta' video: in una scena puoi aggiungere "midcta":"ANTEPRIMA" (adesivo giallo "Scrivi ANTEPRIMA nei commenti" in basso a destra). Test A/B in corso da 07/12: alterna video CON midcta e SENZA a parita' di tipo (es. stesso angolo/durata) e confronta i commenti nel diario. Dopo qualche giorno tieni la versione che porta piu' commenti.
- DINAMISMO (richiesta di Marco, dal 07/12 sera): stesse linee guida di contenuto e stile, ma piu' movimento. Il motore ha gia' testo parola per parola con rimbalzo, zoom lento + colpo di zoom a ogni scena, parallasse in uscita, oggetti che fluttuano e ondeggiano, ingressi da lati alternati. Per ogni scena puoi aggiungere "fx" (anche combinati, separati da spazio): "shake" (tremolio, per problemi/blocchi), "flash" (lampo bianco + whoosh, per svolte), "burst" (scoppio di coriandoli + din, per offerta, prezzo, anteprima, CTA). Usa gli effetti con criterio (1 effetto ogni 2-3 scene, non tutti insieme) e alterna le prop in scene consecutive. Se serve una prop o un movimento nuovo, aggiungilo in webora/engine.html mantenendo lo stesso stile e committalo. Durata 25-35 s, niente voce (la voce e' riservata a Libera di Amare).
- Render: python3 webora/make.py webora/specs/NNN-nome.json webora/videos/NNN-nome.mp4 (circa 1 minuto a video; servono playwright+chromium o google-chrome, ffmpeg, numpy, scipy). Prima fai --stills /tmp/x e guarda i fotogrammi: niente testo tagliato o sovrapposto.

- Voce: NON usarla per WEBORA (Marco l'ha riservata a Libera di Amare dal 07/12). Resta solo l'opzione tecnica --voice, non attiva. Se Marco la richiede di nuovo: aggiungi "say" a ogni scena (testo parlato, numeri e parole difficili scritti per esteso, ~2.3 parole al secondo) e rendi con --voice. Stile di parlato: webora/voice.md. Prova attiva dal 07/12 sul video 001; se Marco non l'ha approvata, continua senza voce.

## 3. Pubblicazione
1. git add webora/videos webora/specs webora/queue.json webora/DIARIO.md; commit; push su main (il link e' https://raw.githubusercontent.com/marco13pala-hub/Vid-o-challenge-/main/webora/videos/NNN-nome.mp4 ; attendi che risponda 200 prima di usarlo).
2. Buffer create_post per ognuno: channelId sopra, schedulingType automatic, mode customScheduled, dueAt di oggi alle 08:00/13:00/19:00 +01:00 (+02:00 in ora legale), assets [{video:{url, metadata:{thumbnailOffset:MS}}}] (THUMBNAIL OBBLIGATORIO: vedi regola sotto), metadata.instagram {type:"reel", shouldShareToFeed:true}, text = didascalia breve + hashtag. Non programmare orari gia' passati: salta lo slot o usa shareNext solo se l'utente lo ha chiesto.
3. Prima controlla list_posts status scheduled sul canale: se i 3 slot di oggi sono gia' occupati non duplicare.
4. Aggiorna webora/queue.json (file, didascalia, angolo, durata, slot, id del post Buffer) e committa.

## 4. Chiusura
Riporta a Marco in 5 righe: cosa ha funzionato ieri, cosa hai cambiato, i 3 video di oggi con orari. Non annunciare nulla che non sia vero.

## 5. Thumbnail (regola fissa, richiesta da Marco)
- OGNI reel deve avere il thumbnail scelto: assets [{video:{url, metadata:{thumbnailOffset:<millisecondi>}}}] (Buffer non accetta immagini caricate per i video: si sceglie un fotogramma).
- Scegli il fotogramma in cui il gancio e' tutto leggibile e non tagliato (verifica con ffmpeg -ss). Valore di partenza: 2000 ms (prima scena).
- Migliora ogni giorno in base alle analytics: annota in DIARIO.md l'offset usato per ogni video e confrontalo con views/reach/engagement (il thumbnail pesa sui click dal profilo e dal feed). Cambia UNA variabile alla volta (es. gancio a 2 s vs scena offerta vs chiusa) e tieni la scelta che rende di piu'. Con pochi dati e' solo un'ipotesi: dillo.
