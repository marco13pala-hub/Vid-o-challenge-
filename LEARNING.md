# Protocollo di apprendimento (valido per entrambi gli agenti: Libera di Amare e WEBORA)

> **MIX DI FORMATI (Marco, 20/12/2026, dal 21/12):** "con la stessa trama i video si bloccano di views": ogni giorno 1 carosello + 1 reel vignette + 1 reel chat animata, formati a rotazione sulle guide, e trama sempre diversa. Le linee guida restano. Dettagli in FORMATI.md.
> **PACCHETTO VIRALITA' (Marco, 17/12/2026, prevale su durate e strutture precedenti):** reel di 28-32 s (mai oltre 32, misurati con ffprobe), 10-12 battute, un meccanismo, un esempio, un consiglio. Lezioni dal reel "Dici no e ti senti un mostro" (53 s, 13 s di visione media = 25%, salti 39,2%, 0 commenti): il gancio funziona, la ritenzione no. Quindi: ciclo aperto nei primi 3 s mantenuto alla fine, un rilancio ogni 7-9 s, finale ad anello che torna al gancio, domanda A/B a meta' (a voce e a schermo) per i commenti, Salvalo + Mandalo a una persona precisa, Segui con il tema vero del reel di domani. Tempo medio e salti si leggono solo dagli Insight di Marco: mai stimarli.
> **LIBERA DI AMARE, STILE VIGNETTE (Marco, 15/12/2026, prevale sulle regole sotto per Libera di Amare):** i reel si fanno con tools/vignette.py seguendo VIGNETTE.md. Le richieste (salva, LIBERA in DM, segui) stanno in chiusura: niente intermezzo Segui al secondo 5 e niente guida al secondo 15. Voce Paola a 1.1.
> **VOCI VELOCI, PULITE E SCANDITE (Marco, 11/12/2026, vale per WEBORA, Lumi e Libera di Amare):** la voce deve andare svelta ma con ogni parola chiara. Velocita' fissa per tutto il video: Paola 1.15 (lumi/fast.py, tools/motore4.py; in tools/motore3.py e tools/tts_piper.py base 1.15, tetto 1.2), Nicola 1.2 (webora/fast.py). Mai sopra 1.2 (la voce si impasta) e mai sotto 1.1 (Marco la vuole veloce): se il testo non entra, si accorcia il "say". Frasi corte con punteggiatura completa, numeri e sigle scritti come si pronunciano, niente parole inglesi difficili (o scritte come si dicono). Musica sempre in ducking sotto la voce. Controllo prima di programmare: picco sotto -1 dBFS, nessun "ATTENZIONE voce", e prima del render rileggi il testo parlato cercando le parole a rischio (nomi, cifre, sigle, parole straniere): scrivile come si pronunciano nel solo testo parlato.
> **THUMBNAIL SEMPRE (Marco, 10/12/2026 sera, vale per WEBORA, Lumi e Libera di Amare):** nessun reel si programma senza copertina curata (tools/thumb.py), file -cop.mp4 (tools/cover.py) e thumbnailOffset 100; dopo create_post controlla nella risposta di Buffer che il video sia il -cop.mp4 e che thumbnailOffset sia 100, altrimenti correggi con edit_post. Se la copertina non si puo' fare, quel reel non si programma.
> **REGOLE FISSE DI MARCO (09/12/2026) - OGNI VIDEO, ENTRAMBI GLI AGENTI, PREVALGONO SU TUTTO IL RESTO.** Prima di programmare un reel controlla tutte e 4:
> 1. **Copertina curata** disegnata apposta (tools/thumb.py) e inserita nel video (tools/cover.py), thumbnailOffset 100. Dettagli: sezione COPERTINA CURATA OBBLIGATORIA.
> 2. **Tre CTA fisse: SALVA + CONDIVIDI + SEGUI**, ognuna con un motivo legato al video, in una scena dedicata (a schermo e a voce) e nella didascalia. Nessuna CTA a rotazione. Dettagli: sezione CTA FISSE.
> 3. **Etichetta "creato con l'IA"**: metadata.instagram.isAiGenerated = true su ogni post Buffer, e verifica nella risposta. Dettagli: sezione ETICHETTA.
> 4. **Voce**: Libera di Amare = Paola (Piper, tools/tts_piper.py, default di tools/motore3.py); WEBORA = Nicola (Kokoro im_nicola, tools/tts.py, webora/make.py). Lettura normale, senza pause aggiunte ne' cambi di tono. Dettagli: sezione VOCI.
> Le istruzioni complete e aggiornate degli agenti sono in agenti/prompt-libera-di-amare.md e agenti/prompt-webora.md.
> Nel riepilogo a Marco scrivi una riga che conferma le 4 regole per i 3 video del giorno.
> **10/12 sera (Marco, Libera di Amare): PROMESSA SEGUI SEMPRE CHIARA.** Nell'intermezzo Segui, nella scena cta e in didascalia si dice in una frase completa COSA trova domani e A COSA serve ("Premi Segui: domani ti do la frase esatta per chiedergli di lei, senza litigare"). Vietate formule vaghe ("domani la frase", "domani il passo dopo"). La freccia scende fino alla FINE del nome del profilo.
Obiettivo: ogni giorno i video devono andare meglio del giorno prima per gancio (hook), thumbnail, contenuto, stile, durata, CTA, orario. Si impara da DUE fonti: i dati del proprio canale e i reel virali nel mondo (virali.md). Mai inventare numeri; con pochi dati le conclusioni sono ipotesi e si dichiarano tali.

## File (ognuno nel proprio progetto)
- Libera di Amare: metrics.csv, PLAYBOOK.md, analytics.md, virali.md (radice del repo). WEBORA: webora/metrics.csv, webora/PLAYBOOK.md, webora/DIARIO.md, webora/virali.md.
- tools/learn.py legge il metrics.csv e classifica le scelte (tipo di gancio, lunghezza gancio, thumbnail, CTA, voce, fx, durata, orario, tema) per ER mediano, commenti, salvataggi+condivisioni e tempo di visione.

## Ciclo quotidiano (prima di creare)
1. DATI: per ogni video inviato da 24 h o piu' (list_posts status sent con includeMetrics) aggiungi/aggiorna UNA riga in metrics.csv (stesso post_id = aggiorna, le metriche maturano nei giorni). Compila anche le colonne di scelta (hook, hook_type = scelta|domanda|shock|numero|storia|errore, hook_words, thumb_offset_ms, thumb_type = gancio|bio|copertina|offerta, cta_type = mi piace|segui|commento|anteprima, voice si/no, fx, topic, durata, slot). Poi esegui python3 tools/learn.py <metrics.csv> e leggi il risultato.
2. VIRALI: ricerca dei reel virali (vedi il tuo prompt/AGENTE.md): schemi con fonte, in virali.md.
3. PLAYBOOK: aggiorna PLAYBOOK.md. Ogni regola ha: enunciato, evidenza (dati propri n=.. / schema virale con fonte), stato (IPOTESI / INDICATIVA / SOLIDA) e data. Promuovi una regola solo quando i dati la confermano; ritira quelle smentite (spostale in "Ritirate" con il motivo). Il playbook e' la memoria che si accumula: leggilo per primo ogni giorno.
4. DECISIONE (sfrutta/esplora): circa 70% dei video segue le regole migliori del playbook, circa 30% testa UNA sola variabile nuova (gancio, thumbnail, durata, CTA, fx, tema) rispetto al video migliore. Scrivi nel diario quale variabile stai testando oggi e quale risultato ti aspetti.
5. SERIE VINCENTE: se un video supera di almeno 1,5 volte l'ER mediano con visualizzazioni sufficienti, fai entro 3 giorni 2 varianti: (a) stessa struttura e gancio simile, tema nuovo; (b) stesso tema, gancio diverso. Se un formato e' sotto la mediana per 3 video di fila, abbandonalo.

## Gancio (hook): scegli tra 5, non scrivere il primo che ti viene
Scrivi 5 ganci diversi, dai un voto da 0 a 2 a ognuno su: (1) momento concreto e riconoscibile, (2) contiene una scelta o una tensione che chiede la risposta, (3) massimo 8 parole, (4) un dubbio che si chiude solo guardando fino in fondo, (5) un beneficio o un dolore preciso per il pubblico, (6) simile a uno schema che nel virali.md/playbook funziona. Usa il piu' alto e annota in diario i ganci scartati.
Regole dei primi 2 secondi: la frase gancio e' gia' sullo schermo e nella voce dal frame 1, niente logo, niente preambolo, niente "ciao".

## ETICHETTA "CREATO CON L'IA" OBBLIGATORIA (Marco, 09/12/2026 ore 14:45 - vale per ENTRAMBI gli agenti)
Ogni reel che programmi su Buffer (Libera di Amare e WEBORA) deve avere l'etichetta di Instagram "creato con l'IA": in create_post metti sempre metadata.instagram.isAiGenerated = true, insieme a type "reel" e shouldShareToFeed true. Dopo la creazione controlla nella risposta di Buffer che isAiGenerated sia true; se e' false, correggi con edit_post (metadata.instagram con type, shouldShareToFeed e isAiGenerated true).

## CTA FISSE: SALVA + CONDIVIDI + SEGUI (Marco, 09/12/2026 ore 14:55 - vale per ENTRAMBI gli agenti; le CTA a rotazione sono ABOLITE)
Ogni reel chiude con TRE call to action, sempre tutte e tre, ognuna con un MOTIVO legato al contenuto del video (mai generico, diverso ogni giorno):
- SALVA + perche' conviene salvarlo (es. "per rileggerlo la prossima volta che sono le 03:12"; "ti serve alla prossima recensione");
- CONDIVIDI + a chi e perche' (es. "con l'amica che controlla sempre il suo accesso"; "a un collega che ha un locale");
- SEGUI + cosa trova domani (es. "domani un altro passo"; "un trucco nuovo ogni giorno").
Dove: (1) nel video, in una scena dedicata prima della chiusa, a schermo e lette dalla voce (Libera di Amare: art "cta" di tools/motore3.py, label "Salva|motivo|Condividi|motivo|Segui|motivo", ~4,6 s; WEBORA: prop "checklist" con items ["Salva: motivo","Condividi: motivo","Segui: motivo"], ~5,6 s); (2) nella didascalia, tre righe finali prima degli hashtag.
Restano fissi: Libera di Amare = guida a meta' video con LINK IN BIO e chiusa con la copertina della guida; WEBORA = risorsa gratuita con la parola chiave a meta' video. Nessun'altra CTA (niente commenta / mi piace / DM a rotazione).

## VOCI (Marco, 09/12/2026, aggiornato alle 14:25)
- Libera di Amare: voce femminile Piper "paola" (tools/tts_piper.py), l'unica voce di Libera di Amare. tools/motore3.py la usa di default (campo spec "voce": "paola"); serve pip install sherpa-onnx==1.12.26 (il modello si scarica da solo).
- WEBORA: voce maschile Kokoro "im_nicola" della skill universal-production-studio (tools/tts.py, velocita' base 1.1, accelerazione max 1.25), usata da webora/make.py; tools/tts.py installa da solo kokoro-onnx e scarica i modelli in ~/yt/models.
- Lettura normale, tutta di seguito (niente pause aggiunte sulla punteggiatura, niente cambio di tono: Marco ha preferito com'era). Se il render stampa "ATTENZIONE voce", accorcia il "say" invece di accelerare.
- Mix: voce pulita (niente saturazione), musica che scende sotto la voce, volume finale normalizzato a -14 LUFS.

## COPERTINA CURATA OBBLIGATORIA (Marco, 09/12/2026 ore 13:50 - vale per ENTRAMBI gli agenti, prevale su ogni regola precedente sul thumbnail)
Ogni reel che pubblichi (Libera di Amare e WEBORA) deve avere una COPERTINA DISEGNATA APPOSTA, curata come le prime del 09/12: thumbs/2026-12-09-amare-copertina.png, thumbs/2026-12-09-andare-copertina.png, webora/videos/009-copertina.png. Non basta piu' scegliere un fotogramma del video.
1. DISEGNO (tools/thumb.py): per ogni video aggiungi una funzione nuova (riusa gli helper: grad, radial, glow_text, shadow, rot_layer, vignette, grain; font Anton, Playfair Display Italic, Poppins in fonts/). La copertina deve far capire l'ARGOMENTO del video a colpo d'occhio:
   - UNA sola idea: il gancio in grande (2-6 parole, es. "03:12", "1 STELLA.", "E' l'ultima volta"), con una seconda riga breve;
   - un OGGETTO-SIMBOLO dell'argomento disegnato bene (telefono con la chat/ultimo accesso, scheda recensione con le stelle, contatore, orologio, schermata...) e, quando serve, un personaggio con un'espressione chiara;
   - profondita': luce/alone, ombre morbide, vignetta, grana leggera; contrasto alto; palette coerente con il video (WEBORA: SEMPRE viola/indigo di brand e pillola con il logo ufficiale webora/logo-brand.jpg cosi' com'e');
   - zona utile: tutto cio' che conta tra y 240 e 1680 (ritaglio 3:4 della griglia del profilo), lontano dal bordo destro in basso (pulsanti di Instagram);
   - mai uguale alla copertina precedente (cambia composizione, colore dominante, oggetto); niente nomi o marchi reali, esempi etichettati "(esempio)"; niente gesti ambigui (es. mano con un solo dito alzato: usa cerchi di tocco o un oggetto).
2. CONTROLLO: guarda la PNG con Read a piena grandezza E ridotta a ~270 px di larghezza (come appare nella griglia): il gancio deve restare leggibile; nessun testo sovrapposto o tagliato.
3. INSERIMENTO: Buffer accetta come copertina solo un fotogramma, quindi: python3 tools/cover.py <video.mp4> <copertina.png> <video>-cop.mp4 (la copertina occupa i primi 0,5 s e sfuma nel video; audio invariato; si adatta da sola a 1080x1920 o 720x1280). Pubblica il file -cop.mp4 con thumbnailOffset = 100. Se ricarichi un file con lo stesso nome usa l'URL raw con lo SHA del commit (raw.githubusercontent.com/.../<sha>/...) perche' la cache di GitHub serve per qualche minuto la versione vecchia.
4. REGISTRO: salva la PNG (Libera di Amare: thumbs/AAAA-MM-GG-<guida>-copertina.png; WEBORA: webora/videos/NNN-copertina.png), committala, e in queue.json/metrics.csv scrivi copertina (percorso), thumb_type "copertina curata: <oggetto-simbolo>", thumb_offset_ms 100. Confronta nei giorni le copertine per tipo di simbolo/composizione (una variabile alla volta) e scrivilo nel diario.
5. Nel riepilogo a Marco: una riga per video con l'idea della copertina.

## Thumbnail (fotogramma: superata dalla copertina curata qui sopra)
Scegli il fotogramma con il gancio intero e leggibile, alto contrasto, nessun elemento a meta' animazione; varia una cosa per volta (offset, scena gancio vs scena offerta/bio); registra thumb_offset_ms e thumb_type in metrics.csv e confrontali con learn.py.

## Retention e rewatch
- Ritmo: nuovo stimolo visivo o parola chiave ogni 2-3 secondi; nessuna scena morta.
- Finale ad anello: l'ultima frase richiama il gancio, cosi' chi guarda tende a rivederlo (le visualizzazioni ripetute pesano).
- Il video deve essere comprensibile anche senza audio (testo a schermo sempre completo).

## Commenti e conversazione
- Primo commento programmato: in create_post usa metadata.instagram.firstComment con una domanda breve e specifica al pubblico (o la parola chiave della CTA), diversa ogni giorno. Aumenta i commenti nei primi minuti.
- La didascalia: prima riga = gancio, poi le tre CTA fisse (salva, condividi, segui) con il loro motivo, 3-5 hashtag pertinenti e ruotati.
- Se i commenti sono sempre zero con CTA a commento, passa a CTA piu' semplici (mi piace / salva / segui) e tieni UN solo test di commento al giorno.

## Qualita' prima di programmare
Guarda almeno 5 fotogrammi. I testi parlati devono avere punteggiatura corretta, nessuna frase tagliata ("ATTENZIONE voce" assente), nessun testo sovrapposto o fuori schermo.

## Revisione settimanale (ogni lunedi', nel riepilogo a Marco)
Riscrivi in 5 righe le regole che hanno retto, quelle smentite, il prossimo test e UNA cosa che Marco puo' fare da solo (es. rispondere ai commenti nella prima ora, aggiungere un canale).
