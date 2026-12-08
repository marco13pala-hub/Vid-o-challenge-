# Diario analytics (Instagram liberadiamareguida)

## 2026-12-07
Fonte: Buffer, 12 post inviati dal 26/11 al 01/12 (il reel frigo del 06/12 non ha ancora metriche). Base ER: Buffer (interazioni / visualizzazioni). Metriche disponibili: visualizzazioni, reach, like, salvataggi, condivisioni, tempo medio di visione. Commenti = 0 su tutti i post; follower guadagnati non disponibili. Con 12 post, tutto e ipotesi.

Totali: 6399 visualizzazioni, 143 like, 9 salvataggi, 4 condivisioni, ER medio 2,84%. Nessun post oltre il 10%.

Migliori:
- "E il suo compleanno. Invii o no?" (01/12 16:10): 1307 views, 50 like, ER 5,03%, 9,7 s di visione media.
- "Le 2 di notte. E lei sa il codice." (30/11 02:50): 2163 views, 54 like, ER 2,97%, 9,9 s.
- "Piu gratti, piu prude" (30/11 11:16): 848 views, 15 like, ER 2,25%.
Peggiori: "5 giorni di silenzio. Poi: Ci sei?" (0 like, ER 0), "Quella spiegazione potrebbe non arrivare mai" (0,7%), "3 ore di indagini. Per un like" (0,8%), "Ti pagano a mi manchi?" (1,2%).

Cosa e andato bene: ganci come scelta concreta in un momento preciso (dilemma "Invii o no?"), personaggi con nome e situazione quotidiana, tempo di visione 9-10 s. Cosa male: ganci astratti o lunghi, metafore senza scelta, orari notturni/mattina presto (post delle 00:20 e 08:13 deboli; ma con 1-2 post per fascia e distribuzione di pubblico incerta, e solo un'ipotesi).
Nessuna CTA produce commenti (0 su 12): il pubblico reagisce con i like, non scrive.

3 regole di oggi:
1. Gancio = momento concreto + scelta ("Guardi o respiri?", "Cambi stazione o resti?").
2. Righe brevissime, una situazione quotidiana riconoscibile, svolta calma a meta.
3. CTA a un solo gesto semplice (mi piace / segui), con una sola prova di commento per misurare se la parola chiave funziona.

Oggi: blu "Parte la vostra canzone" (CTA commenta CANZONE), rossa "Cena a due, il suo telefono vibra" (mi piace), arancio "Batteria al 5%" (mi piace e segui).

## Thumbnail (regola fissa dal 2026-12-07, richiesta da Marco)
Ogni reel ha metadata.thumbnailOffset (millisecondi, fotogramma del video: Buffer non accetta immagini per i video). Partenza: 1200 ms (gancio leggibile, scena 1). Ogni giorno: annota l'offset usato per video e confrontalo con views/reach/engagement; varia UNA cosa alla volta (1200 ms gancio / 6000 ms scena con LINK IN BIO / 13000 ms copertina guida). Oggi: 15:00 e 20:00 a 1200 ms (il reel delle 09:00 e uscito senza). Dati insufficienti per conclusioni: ipotesi.

## Voce (dal 2026-12-07, richiesta di Marco)
Da oggi i reel di Libera di Amare hanno la voce italiana sintetica (--voice). Sostituiti i video ancora programmati di oggi (15:00 Amare, 20:00 Andare); quello delle 09:00 era gia uscito senza voce. Confrontare views, tempo di visione e like dei reel con voce contro quelli senza: dati insufficienti per conclusioni, ipotesi.

## Nuove regole fisse (richiesta di Marco, 2026-12-07)
- Video piu lunghi (28-36 s) per dare tempo alla voce; stesse linee guida di stile; cartoon piu dinamico (movimento continuo, non solo cambi scena).
- L'agente deve ottimizzare ogni giorno non solo con le analytics del canale ma anche con gli schemi dei reel virali nel mondo (virali.md), cambiando una variabile alla volta. I video di oggi (15:00 e 20:00) restano quelli gia sostituiti: il nuovo stile parte da domani.

## 2026-12-08 - Analisi profilo Instagram (Insights 28 giorni) e correzioni
Dati forniti da Marco: 15 reel dal 26/11 al 07/12, 6 follower, 8.040 views, 6.279 viewers, 183 interazioni, 142 visite al profilo. 98% delle views da non-follower (7.895 vs 145). Commenti 0 su tutti i reel. Migliori: Giulia 29/11 (2.164 views, 54 like, 1 salvataggio, 1 follow) e Martina 01/12 (1.309 views, 50 like, 3 salvataggi, 4 repost, 1 follow). Tempo medio 9 s, skip nei primi 3 s 39,2% e 41,4%. Save rate 0,1% e 0,3%.
Diagnosi (ipotesi, 15 reel): la distribuzione c'e, manca la conversione. Gancio che trattiene poco, nessun motivo per salvare o seguire, commento troppo faticoso, pubblicazione a strappi (nessun reel dal 02/12 al 06/12).
Correzioni da oggi, vedi storie.md: racconti a episodi di 15 giorni (3 storie per guida, una dopo l'altra), un episodio al giorno per guida agli orari 09:00/15:00/20:00 senza buchi; scelta TRIPLICE A/B/C; gancio con conflitto e "Nome, giorno X di 15" subito; regola da salvare a scena 5; promessa "Domani scopri la scelta / Giorno X+1" in chiusa; durata 17,6 s (6 scene da 2,3 s). Da fare da Marco: in bio mettere in evidenza la serie in corso.
Misura per la prossima analisi: commenti A/B/C (oggi 0), salvataggi, follow, skip nei primi 3 s per episodio; confrontare episodio 1 vs episodi successivi.

08/12 (voce): i 3 reel di oggi sono stati rigenerati CON voce (make_video.py --voice, voce Piper paola), file *-voce.mp4. Le versioni solo musica sono state tolte. Da qui in poi: sempre --voice.

## 2026-12-08 (giro mattutino 07:10, apprendimento)
Base ER: (like+commenti+salvataggi+condivisioni)/visualizzazioni da Buffer; 14 reel con metriche in metrics.csv (prima era vuoto). ER mediano 1,39%, migliore 4,13% ("E il suo compleanno. Invii o no?"), nessuno vicino al 10%. Commenti 0 su 14. I due reel del 07/12: 09:00 senza voce 70 views, 15:00 con voce 129 views, 0 interazioni, visione media 3,7 s e 5,3 s (metriche immature, meno di 24 h); quello delle 20:00 senza metriche. Con voce n=1: nessuna conclusione. Ganci "scelta" ER mediano 2,95% (n=2, ipotesi).
Virali: nessun reel specifico trovato, vedi virali.md.
Decisione: i 3 reel di oggi (episodio 1 delle storie, 09/15/20) erano gia programmati su Buffer da un giro precedente (02:26 UTC); non ne creo di duplicati ne cambio quelli esistenti. Variabile da testare dal prossimo giro: CTA all'invio.
3 regole di oggi: 1) gancio con scelta concreta; 2) un solo test di variabile per volta; 3) CTA all'invio da provare.
