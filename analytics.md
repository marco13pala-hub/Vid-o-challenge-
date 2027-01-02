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

## 2026-12-09 (giro 07:10) - VIDEO PILOTA dopo le direttive del 09/12 (O, A-N)
### Dati (Buffer, base ER = (like+commenti+salvataggi+condivisioni)/views; metriche aggiornate al 08/12 15:56)
- 17 reel con metriche in metrics.csv. ER mediano 1,60%, migliore 4,13% (compleanno). Nessuno vicino al 10%. Commenti 0 su 17.
- 07/12: da Lui (no voce) 117 views, 3,8 s; Amare 131 views, 0 interazioni, 5,5 s; Andare 137 views, 2 like + 1 salvataggio, 5,9 s.
- 08/12 episodi "giorno 1 di 15": da Lui 85 views, 4,7 s; Amare 109 views, 3,7 s; Andare senza metriche (troppo recente).
- Fine novembre (pre-motore): views mediane ~220, visione 7,1 s; motore 1 (07-08/12): views 85-137, visione 4,7 s. Correlazione: i video recenti, piu' uniformi e con la stessa apertura, trattengono meno. Altre cause possibili nello stesso periodo: buco di pubblicazione 02-05/12, voce, formato episodio. Non e' una causa provata.
- learn.py: voce si 1,51% vs no 1,60% (n=4, indicativo); episodio 1,51% (n=2, ipotesi); formato e stile visivo ora sono colonne.
- Non disponibili da Buffer: visite al profilo, nuovi follower, completamento, retention per secondo, quota non follower (servono dagli Insights).
### Cosa insegnano i virali (vedi virali.md): gesto/sintomo nei primi 2 s, POV, invii (sends) come segnale principale per i non follower, originalita'.
### 3 regole di oggi
1. Gancio-specchio: un gesto nascosto e preciso detto e scritto al fotogramma 0, tre tipi diversi nello stesso giorno.
2. Apertura, palette, personaggio e oggetto diversi per ogni video (motore 3), un cambio visivo ogni 2-3 s, momento memorabile.
3. CTA a rotazione: DM (MEMORIA), commento A/B + segui, invio a un'amica + salva. Guida a meta' con copertina.
### Ganci (5 per video, voto 0-2 su 7 criteri di LEARNING.md + riconoscimento; max 14)
da Lui: "Hai cancellato il suo numero. Ma lo sai ancora a memoria." 12 SCELTO | "Ripeti il suo numero come una preghiera?" 8 | "Non crederesti mai cosa fa la mente dopo una rottura" 7 | "Ogni sera riapri la vostra chat. Poi la chiudi." 10 (usare in futuro) | "Mito: se lo dimentichi, non contava" 8.
Amare: "POV: sono le 03:12. E controlli il suo accesso." 12 SCELTO | "Hai fatto lo zoom sulla sua foto..." 0 (gia' usato) | "Online alle 02:47. Con chi?" 10 | "Confessa: hai il suo profilo tra i preferiti" 9 | "Gelosia o paura di perderlo? A o B" 8.
Andare: "Hai detto e' l'ultima volta. Sette volte." 12 SCELTO | "Dici si prima che finisca la domanda" 9 | "Tipi di ricadute: quale sei?" 8 | "Non e' debolezza: e' paura del silenzio" 9 | "La casa tace e tu gli scrivi" 10.
### Retention Doctor (L3) + Visual Retention Map (M11), sintesi per segmento (sec | vede | ascolta | info | curiosita' | perche' continuare)
da Lui (39,8 s): 0-3 volto triste che guarda giu' + gancio grande, impatto sonoro | gancio | il gesto | "e allora?" | riconoscimento. 3-6,2 telefono: contatto eliminato, poi il numero riappare cifra per cifra (MOMENTO MEMORABILE), whoosh + ding | "la mente lo riscrive" | la mente non cancella | come mai? | stupore visivo. 6,2-8,6 ragazza preoccupata, push-in | semaforo, doccia, tre | concretezza | - | riconoscimento. 8,6-11,4 chat che si scrive e si cancella | dita/cuore | - | - | interazione. 11,4-13,6 PERCHE' gigante (open loop) | domanda | - | perche' non lo dimentico? | domanda aperta. 13,6-16 cambio espressione sorpresa->triste | non e' amore, e' paura | micro-rivelazione | quale paura? | seconda micro-domanda. 16-18,8 primo piano in lacrime | cancelli anche voi due? | il bisogno vero | - | emozione. 18,8-22 copertina + LINK IN BIO | piano 30 giorni | offerta | - | soluzione possibile. 22-24,4 onde | non combattere il ricordo | regola 1 | come? | promessa. 24,4-27,4 orologio, musica diventa luminosa + campanella (svolta) | "lo so" + una cosa per te | gesto pratico | - | sollievo. 27,4-30,4 carte A/B, rivelazione B | stasera cosa fai | scelta | indovina | interazione. 30,4-33 sorriso | memoria = abitudine | payoff | - | . 33-36 primo piano felice | "smettera' di chiamarti" (anello) | chiusura | - | rewatch. 36-39,8 copertina + DM MEMORIA.
Punti deboli trovati e corretti prima del render: gancio che spariva al primo fotogramma (ora visibile da frame 0); testo rimpicciolito (ora va a capo); luna sopra il testo (spostata); telefono sotto il titolo (abbassato); bio con un cuore generico (ora copertina); voce troppo lunga sulla scena A/B (accorciata).
Amare (37,6 s): 0-3 schermata di blocco 03:12 + notifica "Nessun messaggio", impatto | POV ora | - | cosa fa? | riconoscimento. 3-5,8 chat "ultimo accesso 02:47" + occhio che spia | con chi? | tensione | con chi? | open loop. 5,8-8,2 ragazza col telefono che trema | aggiorni ancora | - | - | ritmo. 8,2-11,2 pensieri che arrivano a bolle | chi era? | - | - | identificazione. 11,2-13,8 sorpresa, spot | non cerchi lui | micro-rivelazione | cosa cerco? | domanda. 13,8-16,4 RESTERA' gigante | la prova che restera' | il bisogno vero | - | . 16,4-19 primo piano triste | nessun accesso da' pace | - | - | emozione. 19-22,2 copertina + LINK IN BIO | calmare l'ansia | offerta. 22,2-25,4 carte A/B, rivela B | 03:13 cosa fai | scelta | indovina | interazione. 25,4-28,2 lucchetto che si apre, svolta musicale | telefono giu', 3 respiri | gesto. 28,2-31 calma | chiedi di giorno | - . 31-33,8 sorriso | di giorno vinci tu (anello). 33,8-37,6 chiusa A/B + segui.
Andare (34,6 s): 0-3 contatore 1->7 con tacche che si moltiplicano (MOMENTO MEMORABILE), tick | ultima volta x7 | - | perche' ci ricasca? | riconoscimento. 3-6 chat "mi manchi"/"solo stasera" | - | storia | - | . 6-8,8 vergogna occhi bassi | perche' ci sei ricascata | - | perche'? | open loop. 8,8-11,2 primo piano | non sei debole | micro-ricompensa. 11,2-13,8 SILENZIO gigante | paura del silenzio | il bisogno vero. 13,8-16,4 lacrime | restare sola | emozione. 16,4-19,6 copertina + LINK IN BIO. 19,6-22,6 orologio, svolta musicale | ti rispondo domani | gesto. 22,6-25,2 porta che si apre | 10 minuti, un'ora, un giorno | progressione. 25,2-27,8 decisa->felice | silenzio diventa spazio | payoff. 27,8-30,8 contatore 7->8 | l'ottava volta: domani (anello). 30,8-34,6 chiusa invio a un'amica + salva.
### Controllo tecnico (N7, M12) dopo il render
- ffprobe: 1080x1920, h264 + aac, 39,8 / 37,6 / 34,6 s. Nessun "ATTENZIONE voce" nel render finale.
- Livelli (RMS a finestre di 100 ms): voce (p90) circa 20-22 dB sopra il sottofondo (p10) in tutti e 3; musica in sidechain sotto la voce. Nota: non posso ascoltare l'audio, solo misurarlo.
- Fotogrammi guardati con Read (9-10 per video): testi leggibili, dentro le aree sicure, nessun taglio; primo fotogramma diverso tra i 3 (volto / schermata 03:12 / numero 7) e diverso dagli ultimi 10 reel (sempre ragazza o telefono su sfondo fisso).
- Ancora piatto / da migliorare domani: la ragazza resta ferma nel corpo (si muovono viso e testa, non le braccia); sfondi senza ambiente (stanza, letto, finestra); scene "onde" e "orologio" generiche; carte A/B con testo piccolo; transizione flash un po' forte (ridotta).
### Report per video (N10) e punteggio (N6: hook 20, retention 25, storia 15, visivo 15, emozione 10, condivisione 10, chiarezza 5)
- 09:00 da Lui | obiettivo: riconoscimento + DM | donne che non dimenticano l'ex | gancio gesto nascosto (numero a memoria) | emozione: tenerezza/vergogna -> sollievo | struttura: gesto, paura sotto, gesto pratico, scelta, anello | visivo: notte verde-acqua, ragazza col caschetto, numero che riappare | retention: open loop "perche'" a 11 s, micro-rivelazione a 14 s | condivisione: "lo faccio anch'io" | punteggio 1o giro 74 (gancio sparito al frame 0, testo piccolo, bio generica) -> 2o giro 84 (17/23/12/12/8/7/5) | da testare: gancio "riapri la chat".
- 15:00 Amare | obiettivo: commento A/B + follow | gelosia/controllo notturno | POV 03:12 | emozione: ansia -> calma | struttura: POV, tensione, bisogno, scelta, gesto, anello | visivo: notte prugna, ricci, schermata di blocco e occhio che spia | punteggio 1o giro 75 (telefono sopra il titolo, voce lunga su A/B) -> 2o giro 85 (18/22/13/13/8/7/4) | da testare: stessa struttura con "spunte blu".
- 20:00 Andare | obiettivo: invio a un'amica + salvataggio | dipendenza affettiva | confessione con contatore | emozione: vergogna -> forza | struttura: contatore, ricaduta, vergogna, paura, gesto progressivo, contatore 8 (anello) | visivo: corallo luminoso, coda bionda, tacche che si moltiplicano | punteggio 1o giro 76 (sfondo spot troppo scuro, contatore fermo a 1 nel thumbnail) -> 2o giro 85 (18/22/12/13/9/8/3) | da testare: thumbnail sul numero 7 (2.700 ms).
### Audit dei moduli (N11, pilota 09/12)
A analisi: c'erano motore 1 (make_video.py), learn.py, metrics.csv, PLAYBOOK, LEARNING, virali.md; mancavano STILE.md, audience.md, lab.md, effetti sonori, varieta' di apertura, punteggio. B duplicati: J2/L3/M3 = stesso ritmo -> unica mappa per video qui sopra; J11/M12/N6/N7 -> un'unica riga "qc" e "score" in queue.json. C piano: motore 3 nuovo + file K/L + colonne metriche. D-H: fatto oggi come sotto.
| Modulo | Stato | Implementazione verificata | Problemi |
|---|---|---|---|
| Strategia virale (J) | Implementato ma non verificato | 5 ganci per video, loop, share_reason in queue | nessun dato di pubblicazione ancora |
| Audience Intelligence (K) | Implementato ma non verificato | audience.md, campo audience/cluster in queue | pubblico demografico non disponibile |
| Trend Radar (L1) | Parzialmente implementato | 4 opportunita' con punteggio e URL | nessun dato su reel virali misurati (Instagram non leggibile senza login) |
| Creative Testing (L2) | Implementato ma non verificato | lab.md E1/E2, alternative A/B/C | risultato fra 3 giorni |
| Retention Doctor (L3) | Implementato e verificato | tabella per segmento, correzioni prima del render | retention reale per secondo non fornita da Buffer |
| Follower Conversion (L4) | Parzialmente implementato | sezione Conversione, proposta bio | visite/follower per post non in Buffer |
| Self-Learning (L5) | Implementato e verificato | metrics.csv con colonne nuove, learn.py con format/stile/cluster | campione piccolo |
| Viral Visual Engine (M) | Implementato e verificato | motore3.py: 7 scene nuove, tipografia cinetica, sfx, ducking | corpo del personaggio ancora rigido |
| Emotional Trigger (N2) | Implementato ma non verificato | campo emozione in queue | - |
| Storytelling (N3) | Implementato e verificato | open loop a 11-14 s, svolta, anello in tutti e 3 | - |
| Shareability (N5) | Implementato ma non verificato | share_reason, CTA invio | - |
| Video Scoring (N6) | Implementato e verificato | 2 giri, 84/85/85 | valutazione interna, non previsione |
| Technical Inspection (N7) | Implementato e verificato | ffprobe, livelli RMS, 9-10 fotogrammi per video | audio misurato, non ascoltato |
### Programmazione
Buffer: 09:00 da Lui (6b18f4ed638e076e19a248b2, thumb 1200 ms volto), 15:00 Amare (6b18f4f7e863bd92c5fc5763, thumb 1200 ms schermata 03:12), 20:00 Andare (6b18f4f822af886300e738e1, thumb 2700 ms numero 7). Primo commento rifiutato da Buffer ("First comment requires a paid plan"): testi in queue.json, da pubblicare a mano. Parola chiave DM attiva oggi: MEMORIA (risponde Marco).

## 2026-12-10 (giro 07:10) - prime regole di Marco del 10/12: tre ganci, intermezzo SEGUI, guida in DM al secondo 15
### Dati (Buffer, metriche aggiornate al 09/12 sera; ER = interazioni / visualizzazioni)
- 09/12 09:00 da Lui (numero a memoria, gesto nascosto): 198 views, 8 like, 0 commenti, 0 salvataggi, 0 condivisioni, ER 4,04%, visione media 6,8 s.
- 09/12 15:00 Amare (POV 03:12): il post delle 14:00 su Buffer non ha metriche; c'e' un secondo post delle 14:26 con lo stesso video (172 views, 7 like, ER 4,07%, visione media 9,4 s, la piu' alta dal 01/12). Lo uso come dato del video.
- 09/12 20:00 Andare: inviato alle 20:03, metriche non ancora disponibili.
- Confronto: motore 3 (n=2) ER 4,05%, visione 8,1 s; motore 1 (07-08/12, n=6) ER 1,24%, 4,6 s; fine novembre (n=12) ER 1,69%, 7,1 s. Campione piccolo: IPOTESI.
- Salvataggi e condivisioni ancora 0 nei reel di dicembre (1 salvataggio il 07/12). Commenti 0 su tutti.
- Non disponibili da Buffer: visite al profilo, nuovi follower, DM ricevuti, completamento. Non li stimo.
### Variabile testata oggi (UNA, rispetto al migliore = POV 03:12)
Protagonista con un NOME in un momento preciso, con una scelta: Sara (23:00, rilegge la chat), Marta (lui segue una nuova, A/B), Irene (domenica 21:00). Risultato atteso: visione media >= 8 s e ER >= 4% su almeno 2 dei 3. Confondente: oggi entrano anche le regole fisse di Marco (tre ganci, intermezzo Segui, DM al 15), quindi se migliora non so quale delle due cose ha aiutato; lo dico nei prossimi giorni.
### Ganci (5 per video, voto 0-2 sui 6 criteri di LEARNING; max 12)
da Lui: "Sara rilegge la chat con lui. Ogni sera." (gesto nascosto) 11 SCELTO | "POV: scorri fino al primo buongiorno" 9 | "Confessa: hai ancora la sua felpa" 7 | "Rileggere la chat aiuta a chiudere? No." (mito) 8 | "Archivi o rileggi? A o B" 8.
Amare: "Lui segue una nuova. Chiedi o fai finta di niente?" (scelta A/B) 11 SCELTO | "Hai aperto il suo profilo tre volte" 10 | "POV: confronti il suo sorriso col tuo" 9 | "La gelosia non e' amore: e' paura" (mito) 6 | "Ti senti meno di lei?" 8.
Andare: "Senza un suo messaggio, Irene chi e'?" (domanda scomoda) 11 SCELTO | "Domenica, 21:00. Lui non scrive." 10 | "Confessa: aspetti col telefono in mano" 9 | "Mito: meglio male accompagnata" 7 | "Stasera: aspetti o esci? A/B" 8.
Ganci 2 e 3 (escalation della stessa storia): da Lui 7,4 s "Ma non cerca lui. Cerca la prova che era vero." / 11,4 s "Rilegge per essere pronta. Se lui torna." | Amare 7,7 s "Ora Marta confronta. Il sorriso. I like." / 11,3 s "Alla fine non chiede. Ma per tre giorni e' fredda." | Andare 7,5 s "Non esce. Aspetta col telefono in mano." / 11,4 s "Poi arriva: ehi. E Irene torna a esistere."
### Controllo (fotogramma ogni secondo guardato, ffprobe, livelli)
- 1080x1920 h264+aac, 41,0 / 41,2 / 40,4 s; nessun "ATTENZIONE voce"; voce a velocita' quasi normale (max 1,08, testi accorciati prima del render).
- Intermezzo SEGUI 4,6-7,4 s con freccia e pillola "+ Segui" sopra y 1600, musica abbassata; guida in DM a 15,0 s in tutti e tre; scena cta con SALVA, CONDIVIDI e SEGUI; nessun "link in bio" ne' scritto ne' detto.
- Voce (p90) circa 20-21 dB sopra il fondo (p10). Misurato, non ascoltato.
- Corretto prima del render finale: telefoni vuoti nelle scene "gesto" (ora mostrano chat, nota, scelte), carta A/B con la lettera ripetuta, copertina della guida troppo piccola nella scena DM, schermo vuoto nel gancio di Sara, gancio 3 di Irene su una sola bolla (ora primo piano sorpreso -> felice).
- Punteggi interni (gancio 20, ritmo 25, storia 15, visivo 15, emozione 10, condivisibilita' 10, chiarezza 5): 1o giro 76/77/75 (telefoni vuoti, gancio di Sara mezzo vuoto) -> 2o giro da Lui 83, Amare 84, Andare 82.
- Ancora da migliorare: personaggio senza braccia ne' ambiente (stanza), scene "lock"/"door" generiche.
### Programmazione
Buffer (etichetta IA verificata true su tutti e 3, copertina con thumbnailOffset 100): 09:00 da Lui 6b1a4588eaf8fcd7acaafc9e | 15:00 Amare 6b1a4589c0e3979f17cccd02 | 20:00 Andare 6b1a4589ea9a707d3949bfac. Primo commento da incollare a mano (testi in queue.json). Promesse dell'intermezzo Segui da mantenere entro l'11/12: cosa fare alle 23 al posto di rileggere la chat (da Lui), la frase per chiedere di una persona nuova con calma (Amare), un esercizio per la domenica sera (Andare).

## 2026-12-11 (giro 07:10) - promesse Segui del 10/12 mantenute, ritorno alla seconda persona
### Dati (Buffer, metriche aggiornate al 10/12 alle 15:57 UTC; ER = interazioni / visualizzazioni)
- 09/12 15:00 Amare (POV 03:12, post delle 14:26): 1.132 views, 61 like, 1 salvataggio, 1 condivisione, ER 5,57%, visione media 11,7 s. Miglior reel dal 01/12.
- 09/12 09:00 da Lui (numero a memoria, gesto nascosto): 524 views, 31 like, 2 salvataggi, 3 condivisioni, ER 6,87%, visione 8,1 s.
- 09/12 20:00 Andare (sette volte): 144 views, ER 4,17%, visione 5,1 s.
- 10/12 09:00 da Lui (Sara): 129 views dopo circa 8 ore, ER 3,10%, visione 4,9 s. 10/12 15:00 Amare (Marta): 110 views dopo 2 ore, ER 0,91%, visione 3,7 s. 10/12 20:00 Andare: metriche non ancora disponibili.
- Lettura: i dati del 10/12 sono immaturi (poche ore), ma la visione media e' gia' piu' bassa (3,7-4,9 s contro 8,1-11,7 s dei due migliori del 09/12). Ipotesi: la protagonista con un nome in terza persona fa riconoscere meno della seconda persona. Confondente: dal 10/12 ci sono anche l'intermezzo Segui al secondo 5 e la voce piu' lenta. n piccolo: IPOTESI.
- Non disponibili da Buffer: visite al profilo, nuovi follower, DM ricevuti. Non li stimo.
### Variabile testata oggi (UNA, rispetto al 10/12)
Si torna alla seconda persona ("tu", gesto o momento preciso) come nei due migliori del 09/12; restano uguali le regole fisse (tre ganci, Segui a 4,3-4,8 s, DM a 15,0 s). Risultato atteso: visione media >= 6 s su almeno 2 dei 3. Se resta sotto 5 s anche con il "tu", il sospetto passa all'intermezzo Segui al secondo 5 (da segnalare a Marco, non da togliere: e' una regola sua).
### Ganci (5 per video, voto 0-2 sui 6 criteri; max 12)
da Lui: "Le 23. Il pollice va sulla sua chat." (POV) 11 SCELTO | "Confessa: sai ancora a memoria il primo ti amo" 9 | "Rileggere la chat aiuta? No." (mito) 7 | "Rileggi o dormi? A o B" 8 | "Perche' alle 23 ti manca di piu'?" 8.
Amare: "Hai scritto: chi e' quella? Poi l'hai cancellato." (gesto nascosto) 12 SCELTO | "Chiedere di lei ti fa sembrare gelosa?" 8 | "POV: lui segue una nuova e tu sorridi" 9 | "Accusi o taci? A o B" 9 | "La gelosia si calma tacendo? No." 6.
Andare: "Confessa: il telefono e' a faccia in su." (confessione) 11 SCELTO | "Domenica sera. Aspetti o vivi?" (A/B) 9 | "Ogni vibrazione e' un salto" 9 | "Perche' la domenica fa piu' paura?" 8 | "Mito: se mi scrive, sto bene" 7.
Ganci 2 e 3: da Lui 7,75 s "Ti fermi sul primo ti amo. E lo rileggi." / 11,65 s "Domani sei stanca. E fa di nuovo male." | Amare 7,8 s "Sai come finisce: tu accusi, lui si chiude." / 11,8 s "E la domanda ti resta in gola. Tutta la notte." | Andare 8,05 s "Vibra. Il cuore salta. Non e' lui." / 11,25 s "La serata passa. E tu aspetti."
### Promesse mantenute oggi (dal 10/12)
da Lui: cosa fare alle 23 al posto di rileggere (telefono fuori dalla camera, scrivi a te, una cosa per il corpo). Amare: la frase esatta ("Ho visto che segui una persona nuova. Mi e' salita un po' di ansia. Me ne parli?"). Andare: l'esercizio "tre prima" per la domenica sera.
Promesse nuove per il 12/12: da Lui "la frase da dirti quando ti manca, per non scrivergli"; Amare "cosa fare se lui risponde male"; Andare "la frase per dire di no senza sensi di colpa".
### Controllo
- 1080x1920 h264+aac, 42,4 / 44,2 / 44,1 s. Voce Paola a velocita' 1,0 (tetto 1,05): nessun "ATTENZIONE voce" (testi accorciati e durate delle scene calcolate sulla voce prima del render). Picco audio -1,5 / -1,3 / -1,3 dBFS (Amare abbassato di 0,9 dB dopo il primo render che era a -0,5).
- Fotogramma ogni secondo guardato per tutti e 3: gancio leggibile al fotogramma 0 (copertina) e a 1 s; Segui con freccia verso la fine del nome profilo; DM con copertina e "Scrivimi LIBERA in DM" a 15,0 s; scena cta con SALVA, CONDIVIDI e SEGUI; nessun "link in bio".
- Correzioni prima del render finale: testo che copriva lo chignon (Andare, scena finale) accorciato; scena cta statica per 7 s -> ora la carta che la voce sta dicendo si illumina (cambio visivo ogni ~2,3 s); copertine: cerchio di tocco spostato sulla riga "Lui" (era su "Mamma") e tolto dalla bolla barrata (copriva il testo).
- Punteggi interni: 1o giro 78/80/76 (cta piatta, testo sullo chignon, voce oltre i tempi) -> 2o giro da Lui 84, Amare 86, Andare 84.
- Da migliorare: personaggio ancora senza braccia; carte cta con la riga del motivo piccola.
### Programmazione
Buffer (verificati nella risposta: video -cop con durata uguale, thumbnailOffset 100, etichetta IA true): 09:00 da Lui 6b1b96fa8bef3245b35e4a88 | 15:00 Amare 6b1b96fa661563a3c289cb5d | 20:00 Andare 6b1b96fbf8a960ad80f05bbe. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-12 (giro 07:10) - promesse Segui dell'11/12 mantenute, test del "ponte" prima del Segui
### Dati (Buffer, metriche aggiornate all'11/12 alle 15:58 UTC; ER = interazioni / visualizzazioni)
- 09/12 (prima delle regole del 10/12): da Lui 524 views, ER 6,87%, visione 8,0 s | Amare POV 03:12 1.134 views, ER 5,56%, visione 11,6 s | Andare 156 views, ER 4,49%, visione 5,6 s.
- 10/12 (dati maturi): da Lui 132 views, ER 3,03%, 5,0 s | Amare 114 views, ER 0,88%, 3,8 s | Andare 116 views, ER 0%, 5,3 s.
- 11/12 (dati di 2-8 ore): da Lui 113 views, 0 interazioni, 3,8 s | Amare 65 views, 0, 4,5 s | Andare: metriche non ancora disponibili.
- Lettura: il ritorno al "tu" non ha alzato la visione. Dal 10/12 tutti i reel stanno a 3,8-5,3 s. Il cambio comune e' il pacchetto del 10/12 (intermezzo Segui al secondo 4-5, voce a lettura normale, guida in DM): non posso separare le tre cose. n piccolo, dati immaturi: IPOTESI.
- Non disponibili da Buffer: visite al profilo, nuovi follower, DM ricevuti. Non li stimo.
### Variabile testata oggi (UNA)
"Ponte" tra gancio e Segui: una riga che anticipa la risposta promessa (schema "hook-to-payoff gap"). Restano uguali tu, tre ganci, Segui, DM al 15. Atteso: visione media >= 5,5 s su almeno 2 dei 3. Se resta sotto 5 s, il prossimo passo e' segnalare a Marco i numeri sull'intermezzo Segui (regola sua, non la tocco).
### Ganci (5 per video, voto 0-2 sui 6 criteri; max 12)
da Lui: "Hai scritto: mi manchi. Il pollice e' su Invia." (gesto nascosto) 11 SCELTO | "Confessa: hai un messaggio pronto per lui" 9 | "Scrivergli aiuta a chiudere? No." (mito) 7 | "Invii o cancelli? A o B" 9 | "Perche' la sera ti manca di piu'?" 8.
Amare: "Lui risponde male. Insisti o ti chiudi?" (scelta A/B) 11 SCELTO | "POV: gli chiedi con calma e lui sbuffa" 9 | "Confessa: dopo una risposta brutta sparisci" 9 | "Chiedere e' da gelose? No." (mito) 7 | "Perche' ti blocchi quando risponde male?" 8.
Andare: "POV: lui scrive passi da me? E hai gia' detto si'." (POV) 11 SCELTO | "Confessa: hai cancellato la cena per lui" 10 | "Dire no fa perdere chi ti ama? No." (mito) 7 | "Si' subito o ci penso? A o B" 9 | "Perche' dici si' prima di pensare?" 9.
Ganci 2 e 3: da Lui 8,2 s "Se lo mandi, aspetti." / 11,7 s "Oppure risponde: ok. E fa piu' male." | Amare 8,3 s "Insisti? Litigio. E la gelosa sei tu." / 11,2 s "Ti chiudi? Torna alle tre di notte." | Andare 8,7 s "Se dici no, hai paura che se ne vada." / 12,4 s "Dici si'. E la tua sera diventa sua."
### Promesse mantenute oggi (dall'11/12)
da Lui: la frase da dirti quando ti manca ("Mi manca, ed e' normale. Stasera non devo fare niente."). Amare: cosa fare se lui risponde male (una frase, poi una pausa di dieci respiri). Andare: la frase per dire di no ("Stasera no, ho un impegno con me. Ci sentiamo domani.").
Promesse nuove per il 13/12: da Lui "cosa rispondergli se ti scrive lui, per non ricascarci"; Amare "un esercizio per arrivare calma prima di parlargli"; Andare "cosa fare col senso di colpa dopo il no".
### Controllo
- 1080x1920 h264+aac, 44,8 / 44,6 / 45,0 s (Andare accorciato di 0,3 s sulla chiusa). Voce Paola 1,0 (tetto 1,05), nessun "ATTENZIONE voce"; picco -1,3 / -1,3 / -1,2 dBFS.
- Fotogramma ogni secondo guardato: gancio leggibile al primo fotogramma, ponte prima del Segui, Segui con promessa e freccia verso la fine del nome (4,7-5,1 s), ganci 2 e 3 ai tempi sopra, guida in DM a 15,6 / 15,0 / 15,4 s, scena cta con SALVA, CONDIVIDI e SEGUI, nessun "link in bio".
- Correzioni prima del render: G3 di da Lui su bolle grandi (prima telefono mezzo vuoto), scena "contatti" sbagliata in Andare sostituita da un telefono con i piani annullati, notifica della lockscreen resa sensata ("Giulia: allora stasera ci sei?"), LIBERA poco leggibile su menta e giallo (motore corretto), copertine: cerchio di tocco spostato su Invia, volto non piu' sopra le pillole A/B.
- Punteggi interni: da Lui 85, Amare 84, Andare 83 (un giro: correzioni fatte sulle anteprime prima del render).
### Programmazione
Buffer (verificati nella risposta: video -cop con durata uguale, thumbnailOffset 100, etichetta IA true): 09:00 da Lui 6b1ce8b9669944ad5fba1c56 | 15:00 Amare 6b1ce8b9f30f22d706ad3940 | 20:00 Andare 6b1ce8ba669944ad5fba1c58. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-16 (giro 07:10) - primo giorno dello stile vignette
### Dati (Buffer, metriche aggiornate al 16/12 alle 05:58 UTC; ER = interazioni / visualizzazioni)
- 12/12 (maturi): da Lui 200 views, ER 2,50%, visione 5,9 s | Amare 119 views, 0,84%, 3,0 s | Andare 153 views, 0,65%, 5,2 s. Il "ponte" prima del Segui ha superato i 5,5 s in 1 reel su 3: test non riuscito.
- Pacchetto 10-12/12 (9 reel, Segui al secondo 5 e DM al 15): ER mediano 0,84%, visione media 4,5 s. I 3 reel del 09/12 (motore 3 senza quel pacchetto): ER 4,49-6,87%, visione 5,5-11,6 s. Correlazione, non causa.
- Nessun reel pubblicato dal 13 al 15/12. Stile vignette: 0 video con dati, confronto possibile dal 17/12 e solo indicativo con almeno 3 video.
- Non disponibili da Buffer: visite al profilo, nuovi follower, DM ricevuti.
### Variabile del giorno
Lo stile vignette intero (richieste solo in chiusura, un meccanismo con nome, un esempio) contro il motore 3. Da battere: visione media 4,5 s ed ER mediano 0,84% del pacchetto 10-12/12. Dal 17/12 si cambia UNA sola variabile rispetto al migliore dei tre.
### Ganci (5 per video)
da Lui: "Meno ti scrive, piu' ci pensi" SCELTO | "Un ehi vale tre settimane di silenzio" | "Ti manca perche' sparisce" | "Il suo silenzio ti tiene legata" | "Risponde una volta su dieci. E tu aspetti".
Andare: "Dici no e ti senti un mostro" SCELTO | "Hai ragione, ma chiedi scusa" | "Piu' gli dici si', piu' ti senti in colpa" | "Colpevole di una pizza" | "Un no, tre scuse".
Amare: spec gia' approvato (bias di conferma).
### Controllo
- Da Lui 55,5 s, Amare 56,4 s, Andare 53,3 s; 1080x1920 h264+aac; picco -1,5 / -1,7 / -1,7 dBFS. Un fotogramma al secondo guardato sui due nuovi. Voce non ascoltata: controllati testo, velocita' e livelli.
- Corretti prima del render: nuvola sopra il calendario, croci che nascondevano gli oggetti, mano lontana dal pulsante del distributore, schede sul viso, braccio fuori campo, cuori sul nome in copertina.
- Oggetti nuovi nel motore: vending, pizza, smoke (tostapane). Punteggi interni: da Lui 86, Andare 87.
- Fonti: rinforzo a rapporto variabile (Psychology Today, S. Gillihan PhD; la pagina non usa il nome "intermittente"); ragionamento emotivo (Psychology Tools: la definizione c'e', l'esempio del senso di colpa e' nostro).
### Programmazione
Buffer (verificati nella risposta: durata, thumbnailOffset 100, etichetta IA true): 09:00 da Lui 6b222ce615fab30c3c5de03f | 15:00 Amare 6b222ce6392630679046f6e0 | 20:00 Andare 6b222ce77015302f3321736e. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-17 (giro 07:10) - primi dati dello stile vignette, test sulla durata
### Dati (Buffer, metriche aggiornate al 17/12 alle 04:58 UTC; ER = interazioni / visualizzazioni)
- 16/12 vignette (dati di 10-21 ore, non maturi): da Lui 214 views, ER 1,87%, visione 9,1 s | Amare 318 views, 2,20%, 13,4 s | Andare 726 views, 6,61%, 12,6 s (44 mi piace, 4 salvataggi).
- Visione media vignette 11,7 s (n=3) contro 4,5 s dei 9 reel del 10-12/12; ER mediano 2,20% contro 0,84%. Tutti e tre sopra l'obiettivo del 16/12. n=3: indicativo, e cambiano insieme grafica, struttura e posizione delle richieste, quindi non so quale pesi di piu'.
- Migliore: Andare "Dici no e ti senti un mostro" (situazione + emozione, non "piu'... meno..."). Commenti: 0 su tutti. Non disponibili da Buffer: visite al profilo, nuovi follower, DM.
### Variabile del giorno (UNA)
Durata piu' corta: 45,8-51,1 s contro 53,3-56,4 s. Atteso: percentuale vista sopra quella del 16/12 (da Lui 16%, Amare 24%, Andare 24%) con visione media almeno pari. Temi e meccanismi cambiano per forza: confronto da leggere su piu' giorni.
### Ganci (5 per video)
da Lui: "Ti manca un uomo che non esiste" SCELTO | "Ricordi il tramonto, non la lite" | "Il tuo ex era meglio nei ricordi" | "Ti manca, ma non era cosi'" | "La memoria fa il tifo per lui".
Amare: "Ti dice: ti amo. E tu: sicuro?" SCELTO | "Piu' ti rassicura, meno ci credi" | "Mi ami? Si'. Sicuro?" | "Sei si', sei dubbi nuovi" | "La calma ti dura undici minuti".
Andare: "Stai male. E resti." SCELTO | "Resti perche' hai gia' sofferto troppo" | "Quattro anni non sono un motivo" | "Per non sprecare quattro anni ne sprechi cinque" | "Hai pagato il biglietto, e resti".
### Controllo
- da Lui 46,4 s, Amare 45,8 s, Andare 51,1 s; 1080x1920 h264+aac; picco -1,5 / -1,6 / -1,7 dBFS. Un fotogramma al secondo guardato. Voce non ascoltata: controllati testo, velocita' e livelli.
- Corretti: cinema che copriva il sottotitolo e il viso, stelle sul viso e sulla scritta della polaroid, nuvola sul viso, bilancia sui capelli, secchio etichettato "ansia" (confondeva: ora "calma").
- Oggetti nuovi: photo, cinema, ticket, bucket. Attenzione: "z" e' anche la misura del testo, quindi niente "z":2 su photo/ticket/cinema.
- Punteggi interni: da Lui 89, Amare 88, Andare 89.
### Programmazione
Buffer (verificati nella risposta: durata, thumbnailOffset 100, etichetta IA true): 09:00 da Lui 6b23808db22d0a9fb250524d | 15:00 Amare 6b23808d9e2b71323a1d969f | 20:00 Andare 6b23808ef2e4ce8c6e658dac. Primo commento da incollare a mano (testi in queue.json).

## Reel di riferimento "Dici no e ti senti un mostro" (Andare 16/12) - Insight di Instagram mandati da Marco il 17/12
Durata 53 s; 1.139 visualizzazioni; 79 mi piace (7,8%, sopra la media del profilo); 0 commenti; 8 repost; 9 salvataggi (0,9%, sopra); condivisioni 0,6% (sopra); 2 follow; tempo medio di visualizzazione 13 s (circa 25% del video); percentuale di salti 39,2% (inferiore alla media del profilo: il gancio funziona); nelle prime 24 h curva sopra il reel abituale.
Lettura (Marco): gancio e tema universale funzionano; punti deboli: ritenzione (a 53 s la gente esce a meta'), zero commenti, poche condivisioni. Un solo reel: ipotesi.

## 2026-12-18 (giro 07:10) - primo giorno del pacchetto viralita' (28-32 s)
### Dati (Buffer, metriche aggiornate al 18/12 alle 03:58 UTC; ER = interazioni / visualizzazioni; % vista = visione media / durata)
- 16/12 (maturi): da Lui 237 views, ER 2,79%, 9,3 s (17%) | Amare 951 views, 3,02%, 14,1 s (25%), 5 condivisioni, 6 salvataggi | Andare "Dici no" 1.155 views, 9,79%, 13,9 s (26%), 79 mi piace, 6 condivisioni, 9 salvataggi.
- 17/12 (durata 46-51 s, dati di 9-23 ore): da Lui 183 views, ER 0,58%, 7,8 s (17%) | Amare "Ti dice ti amo. E tu: sicuro?" 1.183 views, 4,75%, 11,6 s (25%), 34 mi piace, 6 condivisioni, 8 salvataggi | Andare 128 views (11 ore), 1,68%, 8,4 s (17%).
- Test 17/12 (durata 46-51 s invece di 53-56 s): la percentuale vista NON e' salita (17-25% contro 16-26%), la visione media in secondi e' scesa (7,8-11,6 s contro 9,3-14,1 s). Accorciare di 5-10 s non basta: la gente esce intorno ai 10-14 s qualunque sia la durata. Ipotesi: serve un motivo per restare (ciclo aperto, rilancio) piu' che meno secondi. Dati del 17 non maturi.
- Stile vignette (n=6): ER mediano 2,91%, visione 10,9 s, salvataggi+condivisioni 6,8 a reel, contro motore 3 (n=12) 0,90%, 5,5 s, 0,6. Commenti: 0 su tutti i 36 reel del csv.
- Amare ha fatto due reel sopra le 900 views di fila (16 e 17/12): la gelosia/ansia nel rapporto rende piu' di da Lui (183-237 views) negli ultimi due giorni. n=2 per guida: ipotesi.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno
Primo giorno delle modifiche a-g di Marco tutte insieme: 30,2-31,4 s, 11-12 battute, promessa nei primi 3 s mantenuta nel "consiglio", domanda A/B a meta' a voce e a schermo, Salvalo + Mandalo all'amica precisa, Segui legato al reel di domani, ultima battuta che torna al gancio. Confronto con "Dici no e ti senti un mostro" (13,9 s, 26%). Atteso: almeno 50% visto (15 s su 30) e almeno 1 commento su 3 reel. Da domani UNA variabile alla volta.
### Ganci (5 per video)
da Lui: "Non vuoi pensarci. E ci pensi di più." SCELTO | "Oggi non ci penso. Ore nove e un quarto." | "Lo hai bloccato. Ci pensi il doppio." | "Piu' lo scacci, piu' torna" (troppo simile al 16/12) | "Hai deciso di dimenticarlo alle nove".
Amare: "Lui sta zitto. E tu sai già perché." SCELTO | "Sai cosa pensa. Non te l'ha detto." | "Cinque minuti di silenzio, tre film in testa" | "Tieni il muso per un pensiero che non ha" | "Lui pensa alla partita. Tu al tradimento."
Andare: "Dici va bene. E ti senti invisibile." SCELTO | "Decidi tu. E mangi sushi per la quinta volta." | "Lui conosce il tuo va bene, non te" | "Va bene, fa niente, decidi tu" | "Sorridi e dentro urli".
### Controllo
- Durate ffprobe sul -cop: da Lui 30,9 s, Amare 30,2 s, Andare 31,4 s; 1080x1920 h264+aac; picco -1,7 / -1,6 / -1,7 dBFS. Foglio e un fotogramma ogni 2 s guardati sui video finali. Voce non ascoltata: controllati testo, velocita' e livelli.
- Corretti: cartelli A/B piu' grandi, cartello SUSHI che copriva le braccia (spostato sotto il titolo), croce invisibile dietro il fumetto nell'anello di Andare (sostituita da "Scelgo io!"), nuvole che toccavano l'etichetta in copertina.
- Promessa del gancio mantenuta: da Lui "il trucco" -> appuntamento alle nove; Amare "la domanda" -> "a cosa pensi?"; Andare "la frase" -> "stasera scelgo io".
- Punteggi interni: da Lui 86, Amare 87, Andare 86.
- Promesse Segui da mantenere domani: da Lui = cosa fare quando vedi una sua foto; Amare = cosa dirgli quando torna tardi; Andare = come dire no senza giustificarti.
### Programmazione
Buffer (verificati nella risposta: durata 30,9 / 30,2 / 31,4 s, thumbnailOffset 100, etichetta IA true): 09:00 da Lui 6b24d09d87fe2d6a44704cdc | 15:00 Amare 6b24d09d4242b7afb6300611 | 20:00 Andare 6b24d09e53ff05cb290741d8. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-19 (giro 07:10) - primi dati del pacchetto viralita' (30-31 s)
### Dati (Buffer, metriche aggiornate al 19/12 alle 02:59 UTC; ER = interazioni / visualizzazioni; % vista = visione media / durata)
- 18/12, 30-31 s, dati di 8-19 ore (non maturi): da Lui 141 views, ER 0%, 6,1 s (20%) | Amare 143 views, 2,26%, 5,2 s (17%) | Andare 120 views (8 ore), 1,74%, 4,9 s (16%), 2 salvataggi. Commenti 0 su 3 (la domanda A/B non ha prodotto commenti per ora). Condivisioni 0.
- Obiettivo del 18/12 (almeno 50% visto e 1 commento) NON raggiunto per ora: la % vista e' piu' bassa del 16-17/12 (16-26%) e le views non sono partite. Dati di meno di un giorno: da rileggere domani.
- 16-17/12 aggiornati: "Dici no" 1.162 views, 9,83%, 13,8 s; "Ti dice ti amo" 1.261 views, 4,68%, 11,8 s, 6 condivisioni, 9 salvataggi; gli altri quattro 155-957 views.
- Lettura onesta: a 30 s la gente esce dopo circa 5 s, prima del cuore dell'esempio. Nel taglio del 18/12 l'esempio stava in una sola battuta e un terzo del video erano richieste: e' sparito il momento comico che c'era nei due reel migliori ("Con i cuoricini", "Dura undici minuti"). Ipotesi, n=3.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno (UNA)
Esempio a escalation comica in 3 battute (sale di tono fino alla battuta che fa ridere) invece di 1 battuta; durata, A/B, invio mirato, LIBERA, Segui e anello invariati. Atteso: visione media sopra 6 s (meglio del 18/12) e almeno un reel sopra le 300 views.
### Ganci (5 per video)
da Lui: "Una sua foto. E torni al primo giorno." SCELTO | "Ingrandisci la sua foto. Due minuti. Poi venti." | "Un cappello orribile, e ci ricaschi" | "Non lo cerchi. Ti appare lui." | "Basta una foto per ricominciare da zero".
Amare: "Tarda venti minuti. Tre tragedie in testa." SCELTO | "Venti minuti: traffico. Un'ora: un'altra." | "Era in fila per la pizza" | "Lo hai già dato per disperso" | "Ritardo di venti minuti, panico di un'ora".
Andare: "No: due lettere. Le scuse: dieci righe." SCELTO | "Dici no e scrivi un romanzo" (troppo simile al 16/12) | "Hai spiegato il tuo no per dieci righe. Lui: ok." | "Nessuno ti chiede perche'. Tu spieghi lo stesso." | "Un no con tre motivi e un gatto".
### Controllo
- Durate ffprobe sul -cop: da Lui 31,2 s, Amare 31,8 s, Andare 31,6 s; 1080x1920 h264+aac; picco -2,0 / -1,8 / -1,7 dBFS. Foglio e un fotogramma ogni 2 s guardati. Voce non ascoltata: controllati testo, velocita' e livelli.
- Corretti: testi tagliati per stare sotto i 32 s (da 35,8 / 37,3 / 33,5 s), lente sul viso nella foto, sirena sopra la testa dell'altra, cartelli A/B piu' grandi, titolo della copertina da Lui troppo largo, calendario sopra il titolo, sveglia sopra il titolo in copertina Amare, fumetto "Ok." sul viso di lui in copertina Andare.
- Promessa del gancio mantenuta: da Lui "cosa fare" -> chiudi l'app e silenzia il profilo; Amare "cosa dirgli" -> "ero in pensiero, mi scrivi?"; Andare "la frase" -> "no, stavolta no. Grazie."
- Promesse Segui del 18/12 mantenute oggi (foto di lui, quando torna tardi, no senza giustificarti). Da mantenere domani: da Lui = cosa rispondere se ti scrive "mi manchi"; Amare = cosa fare se vuoi guardargli il telefono; Andare = perche' lo perdoni sempre subito.
- Punteggi interni: da Lui 86, Amare 88, Andare 88.
### Programmazione
Buffer (verificati nella risposta: durata 31,2 / 31,8 / 31,6 s, thumbnailOffset 100, etichetta IA true): 09:00 da Lui 6b2621cfb69b913abba7625d | 15:00 Amare 6b2621cfa35e6e409da4bac5 | 20:00 Andare 6b2621d0a35e6e409da4bac7. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-20 (giro 07:10) - dati dei reel da 30 s e un reel non uscito
### Dati (Buffer, metriche aggiornate al 20/12 alle 01:59 UTC; ER = interazioni / visualizzazioni; % vista = visione media / durata)
- ATTENZIONE: il reel Amare del 19/12 ("Tarda venti minuti", 15:00) NON e' uscito: Buffer dice "stuck processing" (errore). Oggi lo riprogrammo alle 15:00.
- 19/12 (escalation comica, dati di 7-18 ore): da Lui 163 views, ER 0%, 5,8 s (18%) | Andare 117 views (7 ore), 0%, 6,1 s (19%). 0 commenti, 0 condivisioni, 0 salvataggi.
- 18/12 (piu' maturi, 30-43 ore): da Lui 154 views, 0%, 6,4 s (21%) | Amare 180 views, 2,35%, 5,5 s (18%) | Andare 132 views, 1,61%, 5,6 s (18%), 2 salvataggi.
- Vignette da 30 s (n=5): views 117-180, visione media 5,9 s (18-21%), ER mediano 0%, 0 commenti, salvataggi+condivisioni 0,4 a reel. Vignette da 45-56 s (16-17/12, n=6): views 156-1.263, visione 10,8 s (17-26%), ER mediano 2,88%, 7 salvataggi+condivisioni a reel. La percentuale vista e' simile; i secondi guardati, le views e le interazioni sono piu' bassi a 30 s. n=5 contro 6 e temi diversi: indicativo, non una prova. La durata resta 28-32 s come chiesto da Marco; lo segnalo a Marco con i numeri.
- Escalation comica (19/12) contro esempio in una battuta (18/12): 5,8-6,1 s contro 5,5-6,4 s. Nessuna differenza visibile (n=2 contro 3, dati non maturi).
- Commenti: 0 su tutti i 41 reel del csv, anche con la domanda A/B a voce e a schermo (5 reel).
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno (UNA)
Il nome del meccanismo passa dalla seconda battuta (secondo 3-5, proprio dove la gente esce) a dopo il primo colpo comico dell'esempio (secondo 7-9). Promessa esplicita nei primi 3 s, A/B, invio mirato, LIBERA, Segui e anello invariati. Controllo: l'Amare del 19/12, riprogrammato oggi, ha l'ordine vecchio. Atteso: visione media sopra 6,5 s su da Lui e Andare.
### Ganci (5 per video)
da Lui: "Ti scrive mi manchi. E ti senti in debito." SCELTO | "Mi manchi: due parole, e sei di nuovo sua" | "Lui: mi manchi. Le tue dita: anche tu." | "Ti manca? Lui si'. Alle 23:40." | "Mi manchi: la notifica piu' cara dell'anno".
Andare: "Ti ha ferita. E consoli lui." SCELTO | "Lui chiede scusa. Tu hai gia' perdonato da un'ora." | "Due ore di ritardo. Fa niente in due secondi." | "Perdoni prima che finisca la frase" | "Lui sbaglia. Tu dici: tranquillo."
Amare: reel del 19/12 riprogrammato ("Tarda venti minuti. Tre tragedie in testa.").
### Controllo
- Durate ffprobe sul -cop: da Lui 31,6 s, Andare 31,7 s (Amare 19/12: 31,8 s); 1080x1920 h264+aac; picco -1,6 / -1,5 dBFS. Foglio e un fotogramma ogni 2,5 s guardati. Voce non ascoltata: controllati testo, velocita' e livelli.
- Corretti: bacheca e bilancia tagliate a destra, messaggi del telefono troppo piccoli, testi accorciati (Andare da 34,1 s), telefono coperto dall'etichetta in copertina da Lui, sveglia sopra il titolo in copertina Andare.
- Promessa del gancio mantenuta: da Lui "cosa rispondere" -> "grazie, ti auguro il meglio"; Andare "la frase" -> "ti perdono domani, stasera ci sto male".
- Promesse Segui del 19/12 mantenute oggi: da Lui (se ti scrive mi manchi), Andare (perche' lo perdoni subito). Amare (guardargli il telefono): domani, perche' il 19/12 non e' uscito e oggi esce lui. Da mantenere domani: da Lui = perche' guardi le sue storie; Amare = cosa fare se vuoi guardargli il telefono; Andare = perche' chiedi scusa per tutto.
- Punteggi interni: da Lui 86, Andare 87.
### Programmazione
Buffer (verificati nella risposta: durata 31,6 / 31,8 / 31,7 s, thumbnailOffset 100, etichetta IA true): 09:00 da Lui 6b2773df425e7504c4861151 | 15:00 Amare (reel del 19/12, post nuovo) 6b2773e6ba690c34a1251c9e | 20:00 Andare 6b2773dfc7a6e541bd155386. Il vecchio post Amare in errore e' stato cancellato per evitare doppioni. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-21 (giro 07:10) - primo giorno del mix di formati (giorno A: da Lui carosello, Amare vignette, Andare chat)
### Dati (Buffer, metriche aggiornate al 21/12 alle 00:59 UTC; ER = interazioni / visualizzazioni)
- 20/12, test "nome del meccanismo dopo il primo colpo comico" (dati di 6-17 ore): da Lui 332 views, ER 0,94%, visione 7,4 s (23%) | Andare 753 views, 1,47%, 7,2 s (23%), 1 condivisione, 1 salvataggio. Controllo Amare 19/12 riprogrammato (ordine vecchio): 147 views, 0,74%, 4,1 s (13%).
- Lettura: obiettivo del test (sopra 6,5 s) raggiunto su entrambi; sono i due migliori reel da 30 s per secondi guardati e views (le vignette da 30 s con l'ordine vecchio: 5,5-6,4 s, 117-192 views). n=2 contro 7, dati di meno di un giorno: IPOTESI incoraggiante, si tiene l'ordine nuovo.
- 18-19/12 maturi: 122-192 views, 5,5-6,4 s, 0 commenti. Commenti ancora 0 su tutti i reel.
- Formati: carosello e chat partono oggi, nessun confronto possibile (servono almeno 3 contenuti per formato).
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno
Carosello e chat sono formati nuovi (primo dato di ciascuno). Vignette: UNA variabile, la trama "prima e dopo" invece della storia con colpo di scena; ordine con il nome del meccanismo al secondo 7-8 come il 20/12. Atteso vignette: visione media sopra 7 s.
### Ganci (5 per contenuto)
da Lui (carosello): "Guardi le sue storie. Cerchi te lì dentro." SCELTO | "Non lo segui piu'. Ma sai dov'e' stato." | "Una storia di tre secondi. Tutta la sera." | "Canzone triste: e' per te? No." | "Guardi le sue storie per stare meglio".
Amare (vignette): "Lui dorme. Il suo telefono no." SCELTO | "Controlli il suo telefono e stai meglio. Per poco." | "Il suo telefono e' li'. E ti chiama." | "Ti calmi solo se controlli" | "Guardi il suo telefono. Ti calmi. Per un'ora."
Andare (chat): "Scusa se ti scrivo. Scusa se esisto." SCELTO | "Scusa. Scusa. Scusa. Lui: ok." | "Hai scritto scusa tre volte in un messaggio" | "Chiedi scusa per un messaggio che non ha letto" | "Sbaglia lui. Chiedi scusa tu."
### Controllo
- Durate ffprobe sul -cop: Amare 31,4 s, Andare 31,7 s (prima versione 32,1 s: tagliata una parola e rigenerata); 1080x1920 h264+aac; picco -1,7 / -1,5 dBFS. Foglio e un fotogramma ogni 2,5 s guardati. Voce non ascoltata: controllati testo, velocita' e livelli.
- Carosello: 8 slide 1080x1350 guardate nel foglio e la copertina a piena grandezza e ridotta. Corretti: passi tagliati a destra, nota troppo piccola, slide A/B vuota (aggiunta lei), pill Segui sopra i piedi, telefono attaccato al sottotitolo.
- Reel corretti: cartelli A/B tagliati a sinistra, telefono sul viso di lui, telefono grigio sul braccio nell'anello, telefono sopra il sottotitolo in copertina, personaggino sopra i messaggi nella chat (sostituito da una scena: lei "Mi odia." / lui in palestra).
- Promesse mantenute: carosello "il gesto" -> silenzia le sue storie; Amare "cosa fare" -> dieci minuti + "ho ansia, mi abbracci?"; Andare "la parola" -> grazie dell'attesa.
- Promesse Segui del 20/12 mantenute oggi (storie di lui, telefono, scusa per tutto). Da mantenere domani: da Lui (chat) = le feste senza scrivergli; Amare (carosello) = perche' temi la sua ex; Andare (vignette) = perche' hai paura di stare sola.
- Punteggi interni: carosello 84, Amare 86, Andare 85.
### Programmazione
Buffer (verificati nella risposta): 09:00 da Lui carosello 8 slide in ordine, type post, etichetta IA true 6b28c35069ca630ae2798706 | 15:00 Amare 31,4 s, thumbnailOffset 100, IA true 6b28c49b1ade8fa540ed876d | 20:00 Andare 31,7 s, thumbnailOffset 100, IA true 6b28c49c1ade8fa540ed876e. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-23 (giro 07:10) - niente caroselli: 2 vignette + 1 chat (da Lui), Instagram + TikTok
### Dati (Buffer, metriche Instagram aggiornate al 22/12 alle 22:59 UTC, TikTok al 22/12 alle 12:28 UTC; ER = interazioni / visualizzazioni)
- 22/12: nessun contenuto (giro fermato da Marco).
- 21/12 Instagram: Amare vignette "Lui dorme" 346 views, ER 2,31%, 7,3 s (23%), 1 salvataggio | Andare chat "Scusa se esisto" 116 views, 0%, 5,9 s (19%) | da Lui carosello 5 views, 0 interazioni.
- 21/12 TikTok: Amare 718 views, 15 reazioni, ER 2,09%, 4,7 s | Andare chat 725 views, 15 reazioni, 1 condivisione, 4,4 s | carosello da Lui: ERRORE su TikTok ("TikTok is currently experiencing issues with publishing photo posts", problema noto, vedi status.buffer.com): non riprovato, i caroselli non si fanno piu'.
- 20/12 maturi (Instagram): Andare "Ti ha ferita" 1.160 views, 7,7 s, 1 salvataggio, 1 condivisione (miglior reel da 30 s); da Lui 367 views, 7,4 s; Amare (19/12 riprogrammato) 151 views, 4,5 s.
- TikTok (17-21/12): 234-737 views a reel, visione media 2,7-5,0 s, 0 commenti. Su TikTok le views sono spesso il doppio di Instagram ma i secondi guardati sono circa la meta'.
- Commenti: ancora 0 su tutti i reel, su entrambi i canali.
- Formati: vignette n=15 (visione media 8,1 s), chat n=1, carosello n=1: nessun confronto possibile (servono 3 per formato). Il primo carosello e' andato quasi a zero (5 views): dato singolo, ma coerente con la scelta di Marco di toglierlo.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno (UNA per reel, rispetto al migliore dello stesso formato)
- da Lui (chat): trama "storia con colpo di scena" dentro la chat invece di "frase sbagliata/giusta" (unica chat precedente, Andare 21/12). Atteso: visione sopra 5,9 s.
- Amare (vignette): trama "mito contro realta'" (riferimento: Andare 20/12, 7,7 s). Atteso: sopra 7 s.
- Andare (vignette): trama "cosa direbbe un'amica" (stesso riferimento). Atteso: sopra 7 s.
### Ganci (5 per video; hookscore della skill ig-reel e' tarato sull'inglese: 30-40 per tutti, usato solo come riscontro)
da Lui: "Scrivi auguri. Cancelli. Riscrivi." SCELTO | "E' Natale. E il suo numero ti chiama." | "Non ti manca lui. Ti manca il Natale con lui." | "Un augurio innocente. Ti costa un mese." | "Auguri all'ex: tre lettere, tre settimane di dolore."
Amare: "Conosci il cane della sua ex. Lei, mai vista." SCELTO | "Lei e' il passato. Tu la studi come un esame." | "Non e' gelosia. E' un concorso con una sola concorrente." | "Sei la sua ragazza. Ma ti senti la riserva." | "Hai visto la sua ex. Ora ti senti brutta."
Andare: "Forse non ami lui. Ami non essere sola." SCELTO | "Meglio lui che il divano da sola. Davvero?" | "Resti con lui per paura del sabato sera." | "Ti tratta male. Ma almeno c'e'." (scartato: rischia di normalizzare il maltrattamento) | "Sola a Capodanno? Piuttosto lui." (usato dentro la storia)
### Controllo
- Durate ffprobe sul -cop: da Lui 30,4 s, Amare 30,8 s, Andare 30,6 s (prima versione da Lui 32,0 s: tagliate parole e rigenerato); 1080x1920 h264+aac; picco -1,6 / -1,7 / -1,7 dBFS. Fogli e un fotogramma ogni 2,5 s guardati; copertine guardate a piena grandezza e a 270 px. Voce non ascoltata: controllati testo, velocita' (1.1) e livelli.
- Corretti: calendario attaccato alla testa di lui, barra "ansia" che non c'entrava (sostituita con cartello "Meglio di niente?"), polaroid attaccata all'etichetta in copertina Amare, posa strana in copertina Andare, quaderno del consiglio troppo piccolo.
- Promessa del gancio mantenuta: da Lui "cosa fare" -> scrivi all'amica, non a lui; Amare "la domanda" -> "cosa vedo in lei che voglio per me?"; Andare "l'amica" -> "Capodanno da noi, sola non e' senza nessuno".
- Promesse Segui del 21/12 mantenute oggi (feste senza scrivergli, la sua ex, paura di stare sola). Da mantenere domani: da Lui = se lo incontri alle feste; Amare = l'ansia da spunta blu; Andare = perche' torni sempre da lui.
- ig-human: 0 artefatti (trattini lunghi, caratteri invisibili, parole stock) su copioni e didascalie; il controllo VOICE della skill conta contrazioni e pronomi inglesi, non applicabile all'italiano.
- Punteggi interni: da Lui 86, Amare 85, Andare 85.
### Programmazione
Buffer (verificati nella risposta: canale, orario, durata 30,4 / 30,8 / 30,6 s, thumbnailOffset 100, etichetta IA true su Instagram e TikTok, TikTok isBrandOrganic true):
09:00 da Lui (chat) IG 6b2b67c326d3a0dbe56ee30e / TT 6b2b67c3c966e5f43c126f54 | 15:00 Amare IG 6b2b67d60e2d6912ecda1ad5 / TT 6b2b67d6a7f3c17585c35ef2 | 20:00 Andare IG 6b2b67d70e2d6912ecda1b2d / TT 6b2b67d7a7f3c17585c35ef4. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-24 (giro 07:10) - chat Amare, vignette da Lui e Andare, Instagram + TikTok
### Dati (Buffer; metriche Instagram aggiornate al 23/12 alle 22:00 UTC, TikTok al 23/12 alle 11:30 UTC; ER = interazioni / visualizzazioni)
- 23/12 Instagram (dati di 3-14 ore): da Lui chat "Scrivi auguri" 126 views, ER 0,88%, visione 8,5 s (28% di 30,4 s: la percentuale vista piu' alta dei reel da 30 s finora) | Amare vignette "Il cane della sua ex" 108 views, 0%, 4,6 s (15%) | Andare vignette "Ami non essere sola" 113 views, 0,96%, 5,2 s (17%). 0 commenti, 0 salvataggi, 0 condivisioni.
- 23/12 TikTok: da Lui 203 views, 1 reazione, visione 4,2 s (dati di 3 ore); Amare e Andare ancora a zero perche' le metriche TikTok erano ferme alle 11:30 UTC (non e' un dato).
- 21/12 maturi: Instagram Amare "Lui dorme" 346 views, 7,3 s; Andare chat "Scusa se esisto" 116 views, 5,9 s. TikTok: 720-728 views, 4,4-4,7 s.
- Formati (Instagram): vignette n=17, visione media 7,7 s; chat n=2 (5,9 e 8,5 s): ancora IPOTESI, serve almeno 1 chat in piu'. Il primo segnale e' che la chat tiene bene in percentuale.
- Commenti: ancora 0 su tutti i reel, su entrambi i canali.
- Errore Buffer: il carosello TikTok del 21/12 resta in errore (problema noto di TikTok con le foto, status.buffer.com): non riprovato, i caroselli non si fanno piu'.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno (UNA per reel)
- da Lui (vignette): trama "prima e dopo" (stessa scena rifatta bene). Riferimento: Andare 20/12 (7,7 s). Atteso: sopra 7 s.
- Amare (chat): trama "POV di lei" con le spunte blu (nuove nel motore). Riferimento: chat da Lui 23/12 (8,5 s). Atteso: sopra 7 s.
- Andare (vignette): trama "mito contro realta'". Atteso: sopra 7 s.
### Ganci (5 per video; hookscore ig-reel tarato sull'inglese, solo riscontro: i tre scelti sono primi nel loro gruppo, 39-51)
da Lui: "Lo incontri. Sorridi. Poi piangi in bagno." SCELTO | "Lo incontri a una festa. E torni sua in un minuto." | "Lo vedi al bar. Il cuore: ciao amore." | "Se lo incontri alle feste, ti serve una frase sola." | "Sorridi, ciao, tutto bene. Poi piangi in bagno."
Amare: "Visualizzato. Un minuto dopo: crisi." SCELTO (nato come "alle 21:03 / alle 21:04", accorciato per stare nei 32 s) | "Due spunte blu. E tu scrivi un romanzo." | "Ha letto. Tu hai gia' scritto il suo addio." | "Spunte blu, nessuna risposta. Il tuo cervello: e' finita." | "Un minuto di silenzio. Tre messaggi tuoi."
Andare: "L'hai lasciato quattro volte. Indovina la quinta." SCELTO | "Lo lasci a gennaio. Ci ritorni a febbraio." | "Torni da lui come al vecchio telefono rotto." | "Non torni per amore. Torni per abitudine." | "Hai gia' le valigie pronte. Da tre anni."
### Controllo
- Durate ffprobe sul -cop: da Lui 31,6 s, Amare 31,8 s, Andare 31,3 s (prime versioni 36,1 / 34,2 / 32,5 s: tagliate parole e rigenerate); 1080x1920 h264+aac; picco -1,7 / -1,8 / -1,6 dBFS. Fogli e un fotogramma ogni 2,5 s guardati; copertine a piena grandezza e a 270 px. Voce non ascoltata: controllati testo, velocita' (1.1) e livelli.
- Corretti: cartello "SE... ALLORA" troppo piccolo, personaggino sopra i messaggi nella chat, telefono "rotto" illeggibile (ingrandito + cartello ROTTO), foglietto del consiglio troppo piccolo.
- Promessa del gancio mantenuta: da Lui "la frase" -> "ciao, buone feste" e via dall'amica; Amare "cosa scrivere" -> un messaggio solo ("Fammi sapere quando puoi") e telefono giu'; Andare "la domanda" -> "cosa e' cambiato?".
- Promesse Segui del 23/12 mantenute oggi (se lo incontri alle feste, spunta blu, perche' torni da lui). Da mantenere domani: da Lui = perche' a Capodanno ti manca di piu'; Amare = il mi piace a un'altra; Andare = perche' gli giustifichi tutto.
- ig-human: 0 artefatti su copioni e didascalie; segnala solo "frasi di lunghezza uniforme" sui copioni, voluto (frasi corte per la voce). ig-caption: segnala "nessuna richiesta" perche' non legge l'italiano; la struttura della didascalia segue le regole di Marco.
- Punteggi interni: da Lui 85, Amare 86, Andare 84.
### Programmazione
Buffer (verificati nella risposta: canale, orario, durata 31,6 / 31,8 / 31,3 s, thumbnailOffset 100, etichetta IA true su Instagram e TikTok, TikTok isBrandOrganic true):
09:00 da Lui (vignette) IG 6b2cb937f3f624c49fc0e1c2 / TT 6b2cb93dfbf01ead73f44fb6 | 15:00 Amare (chat) IG 6b2cb950b187c1e57ca1546a / TT 6b2cb950f4651c6202db7679 | 20:00 Andare (vignette) IG 6b2cb95019ced2050a97a0d2 / TT 6b2cb951b187c1e57ca1546c. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-25 (giro 07:10) - chat Andare, vignette da Lui e Amare, Instagram + TikTok
### Dati (Buffer; metriche Instagram aggiornate al 24/12 alle 21:00 UTC, TikTok al 24/12 alle 10:32 UTC; ER = interazioni / visualizzazioni)
- 24/12 Instagram (dati di 2-13 ore): da Lui vignette "Lo incontri" 156 views, ER 0,68%, visione 6,5 s (20%) | Amare chat "Visualizzato" 118 views, 0%, 7,7 s (24%) | Andare vignette "L'hai lasciato quattro volte" 124 views, ER 1,77%, 5,9 s (19%). 0 commenti, 0 salvataggi, 0 condivisioni.
- 24/12 TikTok: da Lui 277 views, 5 reazioni, 5,3 s (dati di 2 ore); Amare e Andare a zero perche' le metriche TikTok erano ferme alle 10:32 UTC (non e' un dato).
- 23/12 TikTok maturi: da Lui chat 511 views, 3,8 s | Amare 716 views, 3,4 s | Andare 699 views, 21 reazioni (ER 3%), 3,8 s. Instagram 23/12 invariato (126-128 / 108 / 113 views).
- Formati (Instagram, reel da 30-32 s): chat n=3 (5,9 / 8,5 / 7,7 s, media 7,4 s, circa 24%) contro vignette dal 18/12 n=13 (media 6,0 s, circa 19%). Primo confronto possibile: la chat tiene di piu' in secondi, ma le views sono simili (116-128 contro 108-1.160). IPOTESI (n=3), da confermare.
- Commenti: ancora 0 su tutti i reel, su entrambi i canali.
- Errore Buffer: solo il vecchio carosello TikTok del 21/12 (problema noto di TikTok con le foto), oltre le 48 ore: niente da riprovare.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno (UNA per reel)
- da Lui (vignette): trama "storia ironica con colpo di scena" (batteria all'1% a mezzanotte). Riferimento: Andare 20/12 (7,7 s). Atteso: sopra 6,5 s.
- Amare (vignette): trama "frase sbagliata contro frase giusta". Atteso: sopra 6 s.
- Andare (chat): trama "cosa direbbe un'amica" dentro la chat (mai usata in chat). Riferimento: chat 23/12 (8,5 s). Atteso: sopra 7,4 s.
### Ganci (5 per video)
da Lui: "Dieci, nove, otto. Pensi a lui." SCELTO (nato come "...E tu pensi a lui", accorciato per stare nei 32 s) | "Mezzanotte. Tutti si baciano. Tu pensi a lui." | "Buon anno a tutti. Tranne al tuo cuore." | "Il conto alla rovescia. E nella testa: lui." | "Capodanno: il giorno in cui ti manca di piu'."
Amare: "Un cuoricino suo. Tre ore tue." SCELTO | "Un mi piace. E tu prepari il processo." | "Ha messo like a lei. Tu: indagine federale." | "Lui mette like. Tu metti l'interrogatorio." | "Un like a un'altra: ti sale tutto?"
Andare: "Lui sbaglia. E tu, la sua avvocata." SCELTO | "Ha dimenticato il tuo compleanno. Tu: era stanco." | "Era stanco. Era il lavoro. Era la luna." | "Gli trovi una scusa prima che la trovi lui." | "Sei la sua avvocata. Gratis."
### Controllo
- Durate ffprobe sul -cop: da Lui 31,5 s, Amare 31,5 s, Andare 31,6 s (prime versioni 36,6 / 36,4 / 38,2 s: tagliate parole, coda 0,6 s, rigenerate); 1080x1920 h264+aac; picco -1,8 / -1,5 / -1,7 dBFS. Fogli e un fotogramma ogni 2,5 s guardati; copertine a piena grandezza e a 270 px. Voce non ascoltata: controllati testo, velocita' (1.1) e livelli.
- Corretti: tazza sopra la testa dell'amica (tolta), stelle sopra il titolo in copertina, post di Chiara troppo piccolo e sopra il titolo in copertina, nuvoletta e cartello 2026|2027 troppo piccoli, cartello COLPA DI ingrandito, freccia inutile tolta.
- Promessa del gancio mantenuta: da Lui "cosa fare a mezzanotte" -> usa il confine, lui resta nell'anno vecchio; Amare "la frase" -> "Quel like mi ha punta. Parliamone?"; Andare "la domanda" -> "lo perdonerei a un'amica?".
- Promesse Segui del 24/12 mantenute oggi (Capodanno, il mi piace a un'altra, perche' gli giustifichi tutto). Da mantenere domani: da Lui (chat) = perche' rileggi le vostre vecchie chat; Amare (vignette) = perche' vuoi sapere sempre dov'e'; Andare (vignette) = perche' ti bastano le briciole.
- ig-human: 0 artefatti su copioni e didascalie; segnala "frasi di lunghezza uniforme" e VOICE basso (misura le contrazioni inglesi): voluto/non applicabile. ig-caption: "nessuna richiesta" perche' non legge l'italiano; la struttura segue le regole di Marco.
- Punteggi interni: da Lui 85, Amare 84, Andare 86.
### Programmazione
Buffer (verificati nella risposta: canale, orario, durata 31,5 / 31,5 / 31,6 s, thumbnailOffset 100, etichetta IA true su Instagram e TikTok, TikTok isBrandOrganic true):
09:00 da Lui (vignette) IG 6b2e0b873b7750b7ea6f7a20 / TT 6b2e0b871444d0e1aa2cc5b1 | 15:00 Amare (vignette) IG 6b2e0b873b7750b7ea6f7a21 / TT 6b2e0b881190b2fe8478bfc7 | 20:00 Andare (chat) IG 6b2e0b886a8dfd2bf7a7ca75 / TT 6b2e0b883b7750b7ea6f7a29. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-26 (giro 07:10) - chat da Lui, vignette Amare e Andare, Instagram + TikTok
### Dati (Buffer; metriche Instagram aggiornate al 25/12 alle 20:00 UTC, TikTok al 25/12 alle 22:07 UTC; ER = interazioni / visualizzazioni)
- 25/12 Instagram (dati di 1-12 ore): da Lui vignette "Dieci, nove, otto" 157 views, ER 1,41%, 5,9 s (19%), 1 salvataggio | Amare vignette "Un cuoricino suo" 315 views, ER 1,89%, 6,4 s (20%) | Andare chat "La sua avvocata" 40 views, 6,3 s (dati di un'ora: non e' un dato).
- 25/12 TikTok: da Lui 742 views, 16 reazioni, 3,8 s | Amare 739 views, 11 reazioni, 2,7 s (la visione piu' bassa su TikTok finora) | Andare 313 views, 5 reazioni, 3,7 s (poche ore).
- 24/12 maturati: Instagram Andare "L'hai lasciato quattro volte" da 124 a 443 views (6,1 s), da Lui 191 views (6,2 s), Amare chat 135 views (7,5 s). TikTok 24/12: 723-746 views, 3,2-4,2 s.
- Formati (Instagram, 30-32 s): chat n=4 con dati (5,9 / 8,5 / 7,5 s + 6,3 s immaturo), media circa 7 s (22-28%); vignette dal 23/12 n=6, media 5,7 s (15-20%). La chat tiene di piu' in secondi, le vignette prendono piu' views (fino a 443 contro 135). IPOTESI (n piccoli, correlazione).
- TikTok: views sempre 700-750 a reel dopo un giorno (sembra un tetto di distribuzione iniziale), visione 2,7-4,7 s. Ancora nessun reel oltre questa soglia.
- Commenti: ancora 0 su tutti i reel, su entrambi i canali. Salvataggi: 1 (da Lui 25/12). Condivisioni: 0 dal 22/12.
- Errori Buffer: solo il vecchio carosello TikTok del 21/12 (problema noto di TikTok con le foto), oltre le 48 ore: niente da riprovare.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno (UNA per reel)
- da Lui (chat): trama "mito contro realta'" dentro la chat (mai usata in chat). Riferimento: chat 23/12 (8,5 s). Atteso: sopra 7 s.
- Amare (vignette): trama "POV di lei" nelle vignette. Riferimento: Amare 21/12 (7,3 s). Atteso: sopra 6,4 s.
- Andare (vignette): trama "lista 3 segnali" (prima volta). Riferimento: Andare 20/12 (7,7 s). Atteso: sopra 6 s.
### Ganci (5 per video; hookscore ig-reel tarato sull'inglese: 30-40 per tutti, solo riscontro)
da Lui: "Rileggi la chat per capire. Capisci sempre meno." SCELTO (paradosso + promessa) | "Marzo, aprile, maggio. Rileggi tutto. Di nuovo." | "Cerchi l'errore nella chat. E' la trentesima volta." | "Non la rileggi per capire. La rileggi per sentirlo." | "Scorri fino al primo ciao. Poi piangi."
Amare: "Dove sei? E adesso? E adesso?" SCELTO (struttura a domande ripetute, mai usata) | "Sai sempre dov'e'. E non sei mai tranquilla." | "Il pallino blu si muove. Il tuo cuore pure." | "Gli scrivi dove sei. Per la quarta volta oggi." | "Lo sai dov'e'. Ma l'ansia resta."
Andare: "Tre briciole che scambi per amore." SCELTO (gancio a numero/lista, mai usato) | "Ti scrive ehi dopo tre giorni. E per te e' una festa." | "Un cuore alla storia. E sei felice tre giorni." | "Ti basta un ehi. Perche' ti aspetti zero." | "Ti da' le briciole. Tu ringrazi per il pane."
### Controllo
- Durate ffprobe sul -cop: da Lui 31,7 s, Amare 31,3 s, Andare 30,5 s (prime versioni dal foglio 33,6 / 31,4 / 32,8 s: tagliate parole e rigenerate); 1080x1920 h264+aac; picco -1,5 / -1,7 / -1,7 dBFS, musica 16-17 dB sotto la voce. Fogli e un fotogramma ogni 2,5 s guardati; copertine a piena grandezza e a 270 px. Voce non ascoltata: controllati testo, velocita' (1.1) e livelli.
- Corretti: chat di da Lui troppo vuota (aggiunti messaggi), freccia girata male (sostituita con nuvoletta "perche'? perche'?"), quaderno del consiglio tagliato a destra (ristretto, due colonne Briciole / Lo voglio), foglietto "Di cosa ho paura?" troppo piccolo, cuore attaccato all'etichetta in copertina Andare (tolto, telefono con le tre briciole).
- Promessa del gancio mantenuta: da Lui "cosa fare" -> archiviala; Amare "perche' lo fai" -> illusione di controllo + "di cosa ho paura?"; Andare "come alzi l'asticella" -> scrivi tre cose che vuoi.
- Promesse Segui del 25/12 mantenute oggi (vecchie chat, sapere dov'e', briciole). Da mantenere domani: da Lui (vignette) = perche' tieni ancora le sue foto; Amare (chat) = perche' ti agita la sua collega; Andare (vignette) = perche' non chiedi di piu'.
- ig-human: 0 artefatti su copioni e didascalie; segnala "frasi di lunghezza uniforme" (voluto, frasi corte per la voce) e il muro di 5 hashtag (portati a 4). ig-caption: "nessuna richiesta" perche' non legge l'italiano; struttura secondo le regole di Marco.
- Punteggi interni: da Lui 86, Amare 85, Andare 85.
### Programmazione
Buffer (verificati nella risposta: canale, orario, durata 31,7 / 31,3 / 30,5 s, thumbnailOffset 100, etichetta IA true su Instagram e TikTok, TikTok isBrandOrganic true):
09:00 da Lui (chat) IG 6b2f5c7d6a8dfd2bf717704b / TT 6b2f5c856a8dfd2bf7177227 | 15:00 Amare (vignette) IG 6b2f5c989150bd720a8edf89 / TT 6b2f5c989150bd720a8edf98 | 20:00 Andare (vignette) IG 6b2f5c9920526577bba99d1e / TT 6b2f5c992b0a87107421d58f. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-27 (giro 07:10) - chat Amare, vignette da Lui e Andare, Instagram + TikTok
### Dati (Buffer; metriche Instagram aggiornate al 26/12 alle 19:01 UTC, TikTok al 26/12 alle 08:36 UTC; ER = interazioni / visualizzazioni)
- NOVITA': Amare 25/12 vignette "Un cuoricino suo. Tre ore tue." (frase sbagliata contro frase giusta, like a un'altra) e' salito a 1.112 views, reach 1.000, 12 reazioni, 2 salvataggi, visione 7,1 s (23%): il migliore dal 17/12 e il terzo sopra le 1.100 views. I tre sopra 1.100 sono tutti di gelosia/coppia con un gesto concreto nel gancio. IPOTESI (n=3).
- 26/12 Instagram (dati di 5-11 ore): da Lui chat "Rileggi la chat" 116 views, 0%, 5,5 s (17%) | Amare vignette "Dove sei? E adesso?" 120 views, ER 0,94%, 3,6 s (12%: la visione piu' bassa dei reel da 30 s) | Andare vignette "Tre briciole" ancora senza metriche.
- 26/12 TikTok: metriche ferme al 26/12 alle 08:36 UTC (da Lui 247 views, 3,4 s dopo 30 minuti; Amare e Andare a zero): non e' un dato.
- 25/12 maturati: Instagram da Lui 252 views (6,0 s, 1 salvataggio), Andare chat 115 views (4,4 s). TikTok 25/12: 611-742 views, 2,7-3,8 s: il tetto di circa 750 views resta.
- Formati (Instagram, 30-32 s): chat n=5 (8,5 / 7,5 / 4,4 / 5,5 s + 5,9 del 21/12) media 6,4 s; vignette dal 23/12 n=8 media 5,7 s, ma le vignette fanno tutte le views alte (443 e 1.112). Ipotesi: la chat trattiene un po' di piu', le vignette si diffondono di piu'. Correlazione, n piccoli.
- Ipotesi sul calo del 26/12 Amare (3,6 s): gancio fatto di sole domande ripetute, senza un oggetto o un gesto riconoscibile. Il 25/12 (1.112 views) aveva un gesto concreto (il cuoricino) e un numero (tre ore).
- Commenti: ancora 0 su tutti i reel, su entrambi i canali. Salvataggi: 3 in tre giorni (2 Amare 25/12, 1 da Lui 25/12). Condivisioni: 0.
- Errori Buffer: solo il vecchio carosello TikTok del 21/12 (problema noto di TikTok con le foto), oltre le 48 ore: niente da riprovare.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno (UNA per reel)
- da Lui (vignette): trama "cosa direbbe un'amica" (prima volta per da Lui in vignette). Riferimento: Amare 25/12 (7,1 s, 1.112 views). Atteso: sopra 6 s.
- Amare (chat): trama "prima e dopo" dentro la chat (stessa chat rifatta bene) + messaggi piu' grandi. Riferimento: chat 23/12 (8,5 s). Atteso: sopra 6,4 s (media chat).
- Andare (vignette): trama "storia ironica con colpo di scena" (lui risponde "ok, resto a casa"). Riferimento: Andare 24/12 (6,1 s, 443 views). Atteso: sopra 6 s.
- Tutti e tre i ganci hanno un gesto o un oggetto concreto (dito su Elimina, la collega, il figurati) per la lezione del 25-26/12.
### Ganci (5 per video)
da Lui: "Il dito su Elimina. Da quaranta minuti." SCELTO | "Ottocento foto di lui. Non ne cancelli una." | "Elimina? Annulla. Elimina? Annulla." | "Non tieni le foto per lui. Le tieni per paura." | "Cancella le sue foto. Il dito non si muove."
Amare: "La collega è simpatica. Tu senti: ti lascio." SCELTO | "Ha nominato la collega. Tu hai già un film." | "Una collega. Tre domande. Zero prove." | "Ride con la collega. Tu prepari l'interrogatorio." (stessa struttura del 25/12, scartato) | "Lei è solo una collega. Il tuo cervello: certo."
Andare: "Volevi chiedere di più. Hai chiesto scusa." SCELTO | "Vuoi una cosa. Dici: figurati, non importa." | "Il tuo compleanno. E dici: non serve che vieni." | "Chiedi poco per non sembrare troppo." | "Figurati, tranquillo. E poi piangi in macchina." (struttura del 24/12, scartato)
### Controllo
- Durate ffprobe sul -cop: da Lui 31,1 s, Amare 31,6 s, Andare 31,5 s (prime versioni dal foglio 34,6 / 35,4 / 36,9 s; da Lui renderizzato a 32,1 s e rifatto togliendo "Ottocento foto"); 1080x1920 h264+aac; picco -1,7 dBFS su tutti, musica 16-18 dB sotto la voce. Fogli e un fotogramma ogni 2,5 s guardati; copertine a piena grandezza e a 270 px. Voce non ascoltata: controllati testo, velocita' (1.1) e livelli.
- Corretti: bilancia girata male e tagliata a destra, cestino e cartelli troppo piccoli, fumetti troppo piccoli (Andare), lei piccola sopra il messaggio "che ho fatto" (spostata), bozza del consiglio illeggibile (diventata messaggio inviato), messaggi della chat ingranditi (mz 64), cestino sopra la polaroid e fumetto sopra l'etichetta nelle copertine.
- Promessa del gancio mantenuta: da Lui "come sbloccarlo" -> tienine tre, il resto in una cartella nascosta; Amare "cosa rispondere" -> "Ahah, cosa ti ha detto?"; Andare "la frase giusta" -> "per me conta, vieni?".
- Promesse Segui del 26/12 mantenute oggi (le sue foto, la sua collega, perche' non chiedi di piu'). Da mantenere domani (28/12: chat Andare, vignette da Lui e Amare): da Lui = perche' stare meglio ti fa sentire in colpa; Amare = perche' ti agiti se lui esce con gli amici; Andare (chat) = perche' ti scusi anche quando hai ragione.
- ig-human: 0 artefatti su copioni e didascalie; segnala solo "frasi di lunghezza uniforme" (voluto, frasi corte per la voce) e VOICE basso (misura le contrazioni inglesi). ig-caption: "nessuna richiesta" perche' non legge l'italiano; struttura secondo le regole di Marco.
- Punteggi interni: da Lui 85, Amare 86, Andare 84.
### Programmazione
Buffer (verificati nella risposta: canale, orario, durata 31,1 / 31,6 / 31,5 s, thumbnailOffset 100, etichetta IA true su Instagram e TikTok, TikTok isBrandOrganic true):
09:00 da Lui (vignette) IG 6b30ae063b7750b7ea54899f / TT 6b30ae076a8dfd2bf78f1c15 | 15:00 Amare (chat) IG 6b30ae1a3b7750b7ea549556 / TT 6b30ae1ac0bef71c69160fe8 | 20:00 Andare (vignette) IG 6b30ae1b37f76de5f0cb1d70 / TT 6b30ae1b3b7750b7ea5497f1. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-28 (giro 07:10, lunedi') - chat Andare, vignette da Lui e Amare, Instagram + TikTok
### Dati (Buffer; Instagram aggiornato al 27/12 alle 18:01 UTC, TikTok al 27/12 alle 07:38 UTC; ER = Eng. Rate di Buffer)
- 27/12 Instagram (dati di 4-10 ore): Amare chat "La collega è simpatica" 175 views, 6 reazioni, ER 4,0%, visione 7,1 s (22%): la chat migliore dal 23/12 per ER | da Lui vignette "Il dito su Elimina" 127 views, 4,9 s | Andare vignette ancora senza metriche.
- 26/12 maturati: Andare "Tre briciole" 314 views, 5,7 s; Amare "Dove sei?" 120 views, 3,6 s (resta la visione piu' bassa); da Lui chat 116 views, 5,5 s.
- TikTok 23-26/12: 513-753 views a reel, visione 2,6-4,2 s; 27/12 ancora a zero (metriche ferme al 27/12 07:38 UTC). Il tetto di circa 750 views resta.
- Formati Instagram (learn.py, tutti i reel): vignette n=24 visione media 7,1 s, ER mediano 1,17%; chat n=6 (questa colonna conta solo le righe gia' etichettate) 6,5 s, ER mediano 0,43%. Le views alte restano tutte vignette (1.112, 443, 314). IPOTESI.
- Commenti: 0 su tutti i reel, su entrambi i canali. Salvataggi: 3 in tutta la settimana. Condivisioni: 0.
- Errori Buffer: solo il vecchio carosello TikTok del 21/12 (problema noto di TikTok con le foto), oltre le 48 ore.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Revisione settimanale (21-27/12)
- Il gancio con un gesto o un oggetto concreto + numero resta l'unico schema sopra le 1.000 views (Amare 25/12 "Un cuoricino suo. Tre ore tue."); i ganci di sole domande vanno peggio (Amare 26/12, 3,6 s).
- La visione media e' ferma tra 3,6 e 7,5 s (12-24% di un reel da 31 s): l'obiettivo del 50% e' lontano. Commenti fermi a zero nonostante la domanda A/B.
- Oggi tutti e tre i ganci hanno gesto + numero o paradosso concreto (cena, sette messaggi, buca).
### Variabile del giorno (UNA per reel)
- da Lui (vignette): trama "mito contro realta'" (ultima vignette da Lui: cosa direbbe un'amica). Riferimento: da Lui 24/12 (6,2 s). Atteso: sopra 6 s.
- Amare (vignette): trama "storia ironica con colpo di scena" (ultima vignette Amare: POV di lei). Riferimento: Amare 25/12 (7,1 s, 1.112 views). Atteso: sopra 6 s.
- Andare (chat): trama "frase sbagliata contro frase giusta" in chat (ultima chat Andare: cosa direbbe un'amica). Riferimento: chat Amare 27/12 (7,1 s). Atteso: sopra 6,5 s.
### Ganci (5 per video; hookscore.py della skill ig-reel e' tarato sull'inglese: tutti 30-39, non usato per scegliere)
da Lui: "Ridi a una cena. E ti senti una traditrice." SCELTO | "Stai bene. E ti senti in colpa." | "Una serata bella. Poi: come ho potuto?" | "Se sto bene, non lo amavo? Falso." | "Ridi con le amiche. Poi ti fermi."
Amare: "Lui va a calcetto. Tu mandi sette messaggi." SCELTO | "Esce con gli amici. Tu esci di testa." | "Due ore di calcetto. Ventitré notifiche tue." | "Ti scrive ok. E il cervello: è finita." | "Va a calcetto. Tu fai l'investigatrice."
Andare: "Ti ha dato buca lui. E chiedi scusa tu." SCELTO | "Quaranta minuti ad aspettarlo. Tu scrivi: scusa." (struttura del 27/12 da Lui, scartato) | "Ha sbagliato lui. Tu: scusa se ti stresso." | "Hai ragione. Scrivi comunque: scusa." | "Scusa se esisto, versione chat."
### Controllo
- Durate ffprobe sul -cop: da Lui 31,4 s, Amare 30,9 s, Andare 31,7 s (prime versioni dal foglio 35,1 / 37,8 / 35,3 s: tagliate battute e parole, voce sempre 1.1). 1080x1920 con audio; picco -1,6/-1,7 dBFS, musica 16-17 dB sotto la voce. Fogli e un fotogramma ogni 2,5 s guardati; copertine a piena grandezza e a 270 px. Voce non ascoltata: controllati testo, velocita' e livelli.
- Corretti: telefono e biglietto d'addio troppo piccoli, polaroid con una testa tagliata, nuvola della copertina da Lui sotto l'etichetta, telefono della copertina Amare attaccato all'etichetta.
- Promessa del gancio mantenuta: da Lui "cosa dirti" -> "è un'emozione, non un fatto"; Amare "quello giusto" -> "Divertiti, ci sentiamo dopo"; Andare "la frase giusta" -> "Ci sono rimasta male. Avvisami".
- Promesse Segui del 27/12 mantenute oggi. Da mantenere domani (29/12: chat da Lui, vignette Amare e Andare): da Lui (chat) = cosa rispondergli se ti scrive a Capodanno; Amare = perche' controlli a che ora era online; Andare = perche' pensi prima a cosa vuole lui.
- ig-human: 0 artefatti; punteggio 45-54 (misura segnali dell'inglese). ig-caption: segnala "nessuna richiesta" perche' non legge l'italiano; struttura secondo le regole di Marco.
- Punteggi interni: da Lui 84, Amare 86, Andare 84.
### Programmazione
Buffer (verificati nella risposta: canale, orario, durata 31,4 / 30,9 / 31,7 s, thumbnailOffset 100, etichetta IA true su Instagram e TikTok, TikTok isBrandOrganic true):
09:00 da Lui (vignette) IG 6b31ff57d04507edc8cd07fb / TT 6b31ff6f65381f754b8f323c | 15:00 Amare (vignette) IG 6b31ff6fd04507edc8cd0fc4 / TT 6b31ff70d04507edc8cd0fc6 | 20:00 Andare (chat) IG 6b31ff70463a1e3678be8cf8 / TT 6b31ff70da623337d27b75ba. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-29 (giro 07:10) - chat da Lui, vignette Amare e Andare, Instagram + TikTok
### Dati (Buffer; Instagram aggiornato al 28/12 alle 17:01 UTC, TikTok al 29/12 alle 05:42 UTC; ER = Eng. Rate di Buffer)
- NOVITA': Amare chat 27/12 "La collega è simpatica" maturato a 298 views, 12 reazioni, ER 5,34%, 2 salvataggi, visione 8,3 s (26%): la migliore chat finora e il secondo reel della settimana dopo il 25/12 (1.113 views, 7,2 s).
- 28/12 Instagram (dati di 3-9 ore): da Lui vignette "Ridi a una cena" 160 views, 7,3 s (23%) | Amare vignette "Lui va a calcetto" 123 views, ER 1,83%, 5,8 s | Andare chat ancora senza metriche.
- 27/12 maturati: da Lui "Il dito su Elimina" 132 views, 4,9 s; Andare "Volevi chiedere di più" 121 views, 4,7 s, ER 0%.
- TikTok 28/12 (giorno prima): da Lui 738 views, 4,3 s, 16 reazioni | Amare 683 views, 3,6 s | Andare chat 715 views, 4,1 s, 19 reazioni e 1 CONDIVISIONE (la prima su TikTok dal 23/12). Tetto di circa 750 views sempre uguale; visione 2,6-4,3 s.
- Formati Instagram (learn.py): vignette n=27 visione media 7,0 s, ER mediano 1,14%; chat n=6 etichettate 6,7 s, ER 0,43% (le chat del 23-26/12 restano basse; la chat Amare del 27/12 e' la migliore). Le views alte restano vignette (1.113, 445, 315) piu' la chat Amare 298. IPOTESI.
- Per guida (learn.py, tutti i reel): Amare ER mediano 1,55% e 6,7 s, Andare 0,95% e 6,1 s, da Lui 0,68% e 6,4 s. Gelosia/controllo resta il tema che rende di piu'.
- Commenti: 0 su tutti i reel, su entrambi i canali, nonostante la domanda A/B. Salvataggi Instagram: 2 (chat Amare 27/12). Condivisioni: 1 (TikTok 28/12).
- Errori Buffer: solo il vecchio carosello TikTok del 21/12 (problema noto di TikTok con le foto), oltre le 48 ore.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno (UNA per reel)
- da Lui (chat): trama "cosa direbbe un'amica" dentro la chat, con l'amica in scena e la slot (ultima chat da Lui 26/12: mito contro realta'). Riferimento: chat Amare 27/12 (8,3 s). Atteso: sopra 6,7 s (media chat).
- Amare (vignette): trama "prima e dopo" (ultima vignette Amare: storia con colpo di scena) con un orario preciso nel gancio. Riferimento: Amare 25/12 (7,2 s, 1.113 views). Atteso: sopra 6 s.
- Andare (vignette): trama "POV di lei" (ultima vignette Andare: storia con colpo di scena). Riferimento: Andare 24/12 (6,1 s, 445 views). Atteso: sopra 5 s (le ultime due Andare 4,7-5,7 s).
### Ganci (5 per video; hookscore della skill ig-reel tarato sull'inglese, non usato)
da Lui: "Tre mesi di silenzio. Poi: buon anno." SCELTO (numero + oggetto concreto + paradosso) | "Ti scrive a mezzanotte. E il tuo anno ricomincia da lui." | "Un cuore a Capodanno. E dimentichi tre mesi." | "Buon anno, dice lui. Buona ricaduta, dici tu." | "Mezzanotte e tre. Il suo nome sul telefono."
Amare: "Ultimo accesso: due e quattordici. E tu non dormi più." SCELTO (orario preciso, struttura nuova) | "Lui dorme. Tu controlli quando era online." (stessa struttura del 28/12, scartato) | "Controlli il suo ultimo accesso. Dieci volte al giorno." | "Era online all'una. Con chi? Con il meteo." | "Online alle due. Sveglia tu alle tre."
Andare: "Sai i suoi gusti a memoria. I tuoi no." SCELTO | "Ti chiede: cosa ti va? E pensi a cosa va a lui." (struttura del 28/12, scartato) | "Scegli la pizza che piace a lui. Da due anni." | "Dove andiamo? Dove vuoi tu. Sempre." | "Il suo film. Il suo ristorante. La tua vita?"
### Controllo
- Durate ffprobe sul -cop: da Lui 30,2 s, Amare 31,7 s, Andare 31,4 s (prime versioni dal foglio 33,6 / 34,7 / 34,3 s: tagliate parole, voce sempre 1.1). 1080x1920 h264+aac; picco -1,6 / -1,8 / -1,7 dBFS. Fogli e un fotogramma ogni 2,5 s guardati; copertine a piena grandezza e a 270 px. Voce non ascoltata: controllati testo, velocita' e livelli.
- Corretti: personaggi piccoli sopra la barra del draft e sopra i messaggi nella chat (tolti), etichetta della slot che usciva ("AUGURI"), nota "ultimo accesso" tagliata nel telefono (diventata un cartello), bilancia tagliata a destra, lei e lui che si incrociavano nella scena del sushi, bacheca della copertina Andare tagliata e mano di lei fuori dal bordo.
- Promessa del gancio mantenuta: da Lui "cosa rispondere" -> "Buon anno anche a te. Punto."; Amare "la soluzione" -> nascondi il tuo ultimo accesso; Andare "la domanda giusta" -> "e io, cosa voglio?".
- Promesse Segui del 28/12 mantenute oggi (Capodanno, ultimo accesso, pensare prima a lui). Da mantenere domani (30/12: chat Amare, vignette da Lui e Andare): da Lui = perche' a gennaio ti manca di piu'; Amare (chat) = cosa rispondere quando ti dice "fidati"; Andare = perche' hai paura di sembrare pesante.
- ig-human: 0 artefatti su copioni e didascalie; segnala solo "frasi di lunghezza uniforme" (voluto per la voce) e SPECIFICITY 0 sui copioni perche' i numeri sono scritti in lettere (regola di Marco). ig-caption: "nessuna richiesta" perche' non legge l'italiano; struttura secondo le regole di Marco.
- Punteggi interni: da Lui 85, Amare 85, Andare 84.
### Programmazione
Buffer (verificati nella risposta: canale, orario, durata 30,2 / 31,7 / 31,4 s, thumbnailOffset 100, etichetta IA true su Instagram e TikTok, TikTok isBrandOrganic true):
09:00 da Lui (chat) IG 6b3351477cf40506c87e4859 / TT 6b3351485a6ad1030a2801fd | 15:00 Amare (vignette) IG 6b33514813c76ae06223d357 / TT 6b3351482e0f5d2fa05c2b38 | 20:00 Andare (vignette) IG 6b33514928d8733306eacf83 / TT 6b3351497cf40506c87e4863. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-30 (giro 07:10) - chat Amare, vignette da Lui e Andare, Instagram + TikTok
### Dati (Buffer; Instagram aggiornato al 29/12 alle 16:08 UTC, TikTok al 30/12 alle 04:44 UTC; ER = Eng. Rate di Buffer)
- NOVITA': chat da Lui 29/12 "Tre mesi di silenzio. Poi: buon anno." su Instagram a 667 views in poche ore, visione media 9,7 s (32%, la piu' alta dal 09/12), 10 reazioni, 5 salvataggi, 1 condivisione, ER 2,7%. Su TikTok 732 views, 5,9 s (la visione TikTok piu' alta finora), 18 reazioni, 2 condivisioni. Primo reel con salvataggi e condivisioni su entrambi i canali.
- 29/12 Instagram (dati di 2 ore): Amare vignette "Ultimo accesso: 2:14" 112 views, 5,3 s, ER 0% | Andare ancora senza metriche.
- 28/12 maturati: da Lui "Ridi a una cena" 183 views, 7,2 s, ER 1,17% | Amare "Lui va a calcetto" 188 views, 6,8 s, ER 1,78% | Andare chat "Ti ha dato buca lui" 114 views, 5,6 s, ER 0%.
- TikTok 29/12 (giorno prima): da Lui chat 732 views, 5,9 s, 2 condivisioni | Amare 739 views, 3,6 s, 14 reazioni | Andare 656 views, 3,2 s, 7 reazioni. Tetto di 650-750 views ancora uguale; la chat da Lui e' l'unica sopra 4,3 s di visione.
- Formati Instagram (learn.py): vignette n=28 visione 6,9 s, ER mediano 1,15%; chat n=8 visione 6,9 s, ER 0,43%. Stessa visione media; le due chat migliori (27/12 Amare, 29/12 da Lui) sono le ultime due, entrambe con dialogo realistico e una sola risposta "giusta" mostrata nella chat. IPOTESI.
- Commenti: ancora 0 su tutti i reel, su entrambi i canali. Salvataggi: 5 (chat da Lui 29/12). Condivisioni: 1 Instagram + 2 TikTok (stesso reel).
- Errori Buffer: solo il vecchio carosello TikTok del 21/12 (problema noto di TikTok con le foto), oltre le 48 ore.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno (UNA per reel)
- da Lui (vignette): trama "storia ironica con colpo di scena" (ultima vignette da Lui 28/12: mito contro realta') con un oggetto fisico nel gancio (piedi gelati). Riferimento: vignette da Lui 28/12 (7,2 s). Atteso: sopra 7 s.
- Amare (chat): trama "frase sbagliata contro frase giusta" (ultima chat Amare 27/12: prima e dopo). Riferimento: chat da Lui 29/12 (9,7 s). Atteso: sopra 8 s.
- Andare (vignette): trama "mito contro realta'" (ultima vignette Andare 29/12: POV di lei). Riferimento: Andare 24/12 (6,1 s, 445 views). Atteso: sopra 5,5 s.
### Ganci (5 per video; hookscore della skill ig-reel tarato sull'inglese, non usato)
da Lui: "Piedi gelati. E ti manca l'ex." SCELTO (oggetto fisico + paradosso ironico) | "Fa freddo. E ti manca lui. Coincidenza? No." | "Gennaio, coperta, te'. E il suo nome in testa." | "Tre gradi fuori. E all'improvviso ti manca." | "Non ti manca lui. Ti manca il caldo." (tenuto per il colpo di scena)
Amare: "Ti dice fidati. E ti fidi meno." SCELTO (paradosso emotivo) | "Cinque domande. Una risposta: fidati." | "Fidati, dice. E tu apri la posizione." | "Esce coi colleghi. Tu prepari l'interrogatorio." | "Fidati e' una parola. Non una prova." (usato come anello)
Andare: "Vuoi scrivere: mi manchi. Scrivi: tutto ok." SCELTO (gesto concreto + contrasto) | "Chiedere ti sembra troppo. Tacere costa di piu'." | "Mi manchi. Cancella. Tutto ok. Invia." | "Ti senti pesante se chiedi. Lui ti vede coraggiosa." (scartato: dice 'lui', la fonte dice 'gli altri') | "Hai paura di disturbare. Da due anni."
### Controllo
- Durate ffprobe sul -cop: da Lui 30,8 s, Amare 31,9 s, Andare 31,2 s (prime versioni dal foglio 33,0 / 35,0 / 33,2 s: tagliate parole, voce sempre 1.1). 1080x1920 h264+aac; picco -1,8 / -1,6 / -1,5 dBFS. Fogli e un fotogramma ogni 2,5 s guardati; copertine a piena grandezza e a 270 px. Voce non ascoltata: controllati testo, velocita' e livelli.
- Corretti: cartello "2°C" sopra la pillola del meccanismo in copertina da Lui, bilancia tagliata a destra (copertina e scena 4 di Andare), primo messaggio della chat tagliato in copertina Amare, emoji calzino non resa nel cartello.
- Promessa del gancio mantenuta: da Lui "cosa fare" -> te' caldo e chiama un'amica; Amare "la frase giusta" -> "Divertiti! Mi scrivi quando torni?"; Andare "la frase giusta" -> "Mi farebbe piacere sentirti di piu'".
- Promesse Segui del 29/12 mantenute oggi (gennaio, fidati, sembrare pesante). Da mantenere domani (31/12: chat Andare, vignette da Lui e Amare): da Lui = cosa fare a mezzanotte se pensi a lui; Amare = perche' a Capodanno la gelosia sale; Andare (chat) = perche' aspetti che sia lui a farti gli auguri.
- ig-human: 0 artefatti su copioni e didascalie; segnala solo "frasi di lunghezza uniforme" (voluto per la voce) e SPECIFICITY bassa sui copioni perche' i numeri sono in lettere (regola di Marco). ig-caption: "nessuna richiesta" perche' non legge l'italiano; struttura secondo le regole di Marco.
- Punteggi interni: da Lui 85, Amare 84, Andare 84.
### Programmazione
Buffer (verificati nella risposta: canale, orario, durata 30,8 / 31,9 / 31,2 s, thumbnailOffset 100, etichetta IA true su Instagram e TikTok, TikTok isBrandOrganic true):
09:00 da Lui (vignette) IG 6b34a27e816c717eb77f939b / TT 6b34a28d57756705bfa03340 | 15:00 Amare (chat) IG 6b34a27eee76f8b08e555ff2 / TT 6b34a28e929979eff7a27503 | 20:00 Andare (vignette) IG 6b34a27e131484acae5b1e2c / TT 6b34a28e83506ddadd1e64d3. Primo commento da incollare a mano (testi in queue.json).

## 2026-12-31 (giro 07:10) - chat Andare, vignette da Lui e Amare, Instagram + TikTok
### Dati (Buffer; Instagram aggiornato al 30/12 alle 16:08 UTC, TikTok al 31/12 alle 03:46 UTC; ER = Eng. Rate di Buffer)
- NOVITA': chat da Lui 29/12 "Tre mesi di silenzio. Poi: buon anno." maturata su Instagram a 1.138 views, 9,1 s di visione (30%), 22 reazioni, 7 salvataggi, 1 condivisione, ER 2,94%: e' il reel con piu' views e salvataggi da quando ci sono le vignette, alla pari con "Dici no e ti senti un mostro" (1.139). Su TikTok 736 views, 5,9 s, 2 condivisioni.
- 30/12 Instagram (dati di 2-8 ore): da Lui vignette "Piedi gelati" 124 views, 7,1 s, 2 condivisioni, ER 1,77% | Amare chat "Ti dice fidati" 92 views, 3,9 s, ER 1,14% | Andare vignette ancora senza metriche.
- 29/12 maturati: Amare vignette "Ultimo accesso: 2:14" 126 views, 5,3 s, ER 0% | Andare vignette "Sai i suoi gusti" 114 views, 4,4 s, ER 2,88%.
- TikTok 30/12 (giorno prima): da Lui "Piedi gelati" 758 views, 4,2 s, 22 reazioni, 4 CONDIVISIONI (record TikTok) | Amare chat "fidati" 700 views, 2,7 s (la visione TikTok piu' bassa) | Andare 625 views, 4,0 s, 12 reazioni. Tetto 625-760 views invariato.
- Formati Instagram (learn.py): vignette n=30 visione 6,9 s, ER mediano 1,18%, salv+cond 1,7; chat n=9 visione 6,5 s, ER 0,86%, salv+cond 1,1. Le chat vanno o molto bene (29/12 da Lui, 27/12 Amare) o male (30/12 Amare, 28/12 Andare). IPOTESI: le due chat forti mostrano un messaggio di lui che "punge" e lei che sta per sbagliare risposta; quella debole del 30/12 apre con un messaggio neutro di lui ("esco coi colleghi").
- Commenti: ancora 0 su tutti i reel, su entrambi i canali. Salvataggi Instagram: 7 (chat da Lui 29/12). Condivisioni: Instagram 3 (29/12 da Lui 1, 30/12 da Lui 2), TikTok 6 (29/12 da Lui 2, 30/12 da Lui 4). Le condivisioni arrivano quasi solo da Libera da Lui.
- Errori Buffer: solo il vecchio carosello TikTok del 21/12 (problema noto di TikTok con le foto), oltre le 48 ore.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
### Variabile del giorno (UNA per reel)
- da Lui (vignette): trama "prima e dopo" (ultima vignette da Lui 30/12: storia con colpo di scena), gancio con conto alla rovescia. Riferimento: vignette da Lui 28/12 e 30/12 (7,1-7,2 s). Atteso: sopra 7 s.
- Amare (vignette): trama "cosa direbbe un'amica" (ultima vignette Amare 29/12: prima e dopo), tre personaggi nel gancio. Riferimento: Amare 25/12 (7,2 s, 1.113 views). Atteso: sopra 6 s.
- Andare (chat): trama "storia ironica con colpo di scena" (ultima chat Andare 28/12: frase sbagliata/giusta), messaggio di lui che "punge" (auguri copiati e incollati). Riferimento: chat da Lui 29/12 (9,1 s). Atteso: sopra 6,5 s (media chat).
### Ganci (5 per video; hookscore della skill ig-reel tarato sull'inglese, non usato)
da Lui: "Tre, due, uno. E pensi a lui." SCELTO (conto alla rovescia: struttura mai usata) | "Mezzanotte. Tutti brindano. Tu pensi a lui." | "Brindi con le amiche. Il bicchiere dice: lui." | "E se fossimo ancora insieme? Mezzanotte, il pensiero." (domanda, scartato) | "Il countdown finisce. Il film su di lui comincia." (parola inglese)
Amare: "A mezzanotte abbraccia tutti. Tu vedi solo lei." SCELTO (gesto concreto + paradosso) | "Un abbraccio di auguri. E tu prepari il processo." | "Auguri, bacio, abbraccio. Per te: tradimento." | "Lui abbraccia la cugina. Tu esplodi." | "Perche' a Capodanno la gelosia sale?" (domanda, scartato)
Andare: "Aspetti i suoi auguri. Sono le due." SCELTO (orario + attesa) | "Mezzanotte e zero uno. Lui non scrive. Tu nemmeno." | "Hai scritto auguri. Cancellato. Aspetti lui." | "Il telefono in mano da mezzanotte. Per un auguri." | "Auguri a tutti. Tranne a lui."
### Controllo
- Durate ffprobe sul -cop: da Lui 31,2 s, Amare 31,2 s, Andare 31,6 s (prime versioni dal foglio 34-38,8 s e da Lui 32,3 s al primo render: tagliate parole, voce sempre 1.1). 1080x1920 h264+aac; picco -1,7 / -1,7 / -1,8 dBFS. Fogli e un fotogramma ogni 2,5 s guardati; copertine a piena grandezza e a 270 px. Voce non ascoltata: controllati testo, velocita' e livelli.
- Corretti: bilancia tagliata a destra (da Lui), cartelli "ABBRACCI" e "Lo farebbe chiunque?" col testo fuori dal bordo (Amare), segno di rabbia lontano dalla testa in copertina Amare, messaggio di emoji fuori dalla bolla e bozza "cancellata" che restava visibile (Andare: ora "non invii"), errore del motore con balance (l/r devono essere liste).
- Promessa del gancio mantenuta: da Lui "cosa fare" -> finisci la frase vera e brindi con chi c'e'; Amare "la domanda che ti calma" -> "lo farebbe chiunque?"; Andare "cosa fare" -> scrivi tu, poi giu' il telefono.
- Promesse Segui del 30/12 mantenute oggi (mezzanotte e lui, gelosia di Capodanno, aspettare i suoi auguri). Da mantenere domani (01/01: chat da Lui, vignette Amare e Andare): da Lui (chat) = perche' a gennaio ti viene voglia di scrivergli; Amare = perche' ti brucia un suo like; Andare = perche' ti accontenti delle briciole.
- ig-human: 0 artefatti su copioni e didascalie; VOICE e SPECIFICITY bassi perche' il controllo legge l'inglese (contrazioni) e i numeri sono in lettere (regola di Marco). ig-caption: "nessuna richiesta" perche' non legge l'italiano; struttura secondo le regole di Marco.
- Punteggi interni: da Lui 84, Amare 85, Andare 84.
### Programmazione
Buffer (verificati nella risposta: canale, orario, durata 31,2 / 31,2 / 31,6 s, thumbnailOffset 100, etichetta IA true su Instagram e TikTok, TikTok isBrandOrganic true):
09:00 da Lui (vignette) IG 6b35f4681ce30ac4b7516dcb / TT 6b35f4685871fb99d5b4bb71 | 15:00 Amare (vignette) IG 6b35f4691ce30ac4b7516dce / TT 6b35f4692d966fc1e30727e1 | 20:00 Andare (chat) IG 6b35f4691ce30ac4b7516dcf / TT 6b35f46a6fcef7f14c611a99. Primo commento da incollare a mano (testi in queue.json).

## 2027-01-01 (giro 07:10) - chat da Lui, vignette Amare e Andare, Instagram + TikTok
### Dati (Buffer; Instagram e TikTok aggiornati tra il 31/12 sera e il 01/01 mattina; ER = Eng. Rate di Buffer)
- 31/12 Instagram (dati di poche ore): Amare vignette "A mezzanotte abbraccia tutti" 157 views, 9,4 s di visione (31%), ER 0,71% | da Lui vignette "Tre, due, uno" 150 views, 7,0 s, ER 0,77% | Andare chat "Aspetti i suoi auguri" ancora senza metriche.
- TikTok 31/12 (giorno prima): Amare 714 views, 5,2 s (la visione TikTok piu' alta da giorni), 27 reazioni, ER 3,78% | da Lui 675 views, 3,2 s | Andare chat 545 views, 2,9 s (dati parziali). 0 condivisioni TikTok ieri.
- 30/12 maturati su Instagram: da Lui "Piedi gelati" 129 views, 6,8 s, 2 condivisioni | Amare chat "fidati" 110 views, 4,4 s | Andare vignette 117 views, 5,0 s, ER 0%.
- Formati Instagram (learn.py): vignette n=33 visione 6,9 s, ER mediano 1,14%, salv+cond 1,6; chat n=9 visione 6,6 s, ER 0,85%, salv+cond 1,1. Differenza piccola: IPOTESI.
- Commenti: ancora 0 su tutti i reel, su entrambi i canali.
- Errori Buffer: solo il vecchio carosello TikTok del 21/12 (problema noto di TikTok con le foto), oltre le 48 ore.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
- Ricerca del giorno: schema "Non e' X. E' Y." indicato come struttura forte nei contenuti di psicologia (blitzcutai.com, blog di un venditore: opinione) e gancio a schermo entro 1-2 s (buffer.com/resources/good-hooks). Usato come gancio di riserva, non scelto.
### Variabile del giorno (UNA per reel)
- da Lui (chat): trama "POV di lei" (ultima chat da Lui 29/12: cosa direbbe un'amica). Riferimento: chat da Lui 29/12 (9,1 s). Atteso: sopra 6,5 s.
- Amare (vignette): trama "lista 3" (tre film) (ultima vignette Amare 31/12: cosa direbbe un'amica). Riferimento: Amare 31/12 (9,4 s prime ore). Atteso: sopra 7 s.
- Andare (vignette): trama "prima e dopo" (ultima vignette Andare 30/12: mito contro realta'). Riferimento: Andare 30/12 (5,0 s). Atteso: sopra 5,5 s.
### Ganci (5 per video)
da Lui: "Gli scrivi per chiudere. E riapri tutto." SCELTO (paradosso) | "Primo gennaio. Vuoi solo chiudere bene." | "Non e' nostalgia. E' bisogno di chiudere." (schema Non e' X, riserva) | "Volevi due righe. Hai scritto un tema." | "Anno nuovo, messaggio vecchio."
Amare: "Mette un like. Tu scrivi il divorzio." SCELTO (paradosso ironico) | "Non e' gelosia. E' lettura del pensiero." | "Un like. Tre film. Zero fatti." | "Lui scrolla. Tu indaghi." | "Un pollice suo. Una notte tua." (troppo simile al 25/12)
Andare: "Ti scrive ogni tre giorni. E lo ringrazi." SCELTO (numero + paradosso) | "Non e' pazienza. E' quanto pensi di valere." | "Un ehi dopo tre giorni. Ti sembra tanto." | "Briciole. E tu dici: grazie." | "Ti accontenti? No. Ti confermi."
### Controllo
- Durate ffprobe sul -cop: da Lui 31,2 s, Amare 30,4 s, Andare 31,5 s (prime versioni dal foglio 33,0 / 32,3 / 35,5 s: tagliate parole e una battuta, voce sempre 1.1). 1080x1920 h264+aac; picco -1,9 / -1,7 / -1,6 dBFS. Fogli e un fotogramma ogni 3 s guardati; copertine a piena grandezza e a 270 px. Voce non ascoltata: controllati testo, velocita' e livelli.
- Corretti: testo del cinema piccolo e poltrone sopra la testa di lei (Amare), telefono sopra la scritta "autoverifica" in copertina Andare, foglio DIVORZIO troppo piccolo in copertina Amare, testo del telefono piccolo (Andare).
- Promessa del gancio mantenuta: da Lui "come si chiude davvero" -> il punto lo scrivi a te; Amare "la frase che lo spegne" -> "Ho visto il like, mi ha punto"; Andare "cosa rispondere" -> "mi piace sentirti. Piu' spesso".
- Promesse Segui del 31/12 mantenute oggi (perche' a gennaio vuoi scrivergli, perche' ti brucia un like, perche' ti accontenti delle briciole). Da mantenere domani (02/01: chat Amare, vignette da Lui e Andare): da Lui = perche' adesso lo ricordi migliore di com'era; Amare (chat) = perche' lo metti alla prova; Andare = perche' confondi l'ansia con l'amore.
- ig-human: 0 artefatti; segnala frasi di lunghezza uniforme nei copioni (voluto: frasi corte per Paola). Hashtag ridotti a 4. ig-caption: struttura secondo le regole di Marco (le richieste multiple sono sue).
- Punteggi interni: da Lui 84, Amare 85, Andare 84.
### Programmazione
Buffer (verificati nella risposta: canale, orario, durata 31,2 / 30,4 / 31,5 s, thumbnailOffset 100, etichetta IA true su Instagram e TikTok, TikTok isBrandOrganic true):
09:00 da Lui (chat) IG 6b3745c9392b2fb2d38b3686 / TT 6b3745ca85d68a419c0d0207 | 15:00 Amare (vignette) IG 6b3745ca57624d7ef796f5b6 / TT 6b3745cb4ded4d9c91cb1038 | 20:00 Andare (vignette) IG 6b3745cb85d68a419c0d0209 / TT 6b3745cb4ded4d9c91cb1040. Primo commento da incollare a mano (testi in queue.json).

## 2027-01-02 (giro 07:08) - chat Amare, vignette da Lui e Andare, Instagram + TikTok
### Dati (Buffer; Instagram aggiornato al 01/01 alle 16:09 UTC, TikTok al 02/01 alle 01:50 UTC; ER = Eng. Rate di Buffer)
- NOVITA': vignette Amare 31/12 "A mezzanotte abbraccia tutti" maturata su Instagram a 703 views (da 157), 8,8 s di visione (28%), ma 1 sola reazione e 0 salvataggi (ER 0,15%). E' il terzo reel per views da quando ci sono le vignette, dopo i due sopra le 1.100.
- 01/01 Instagram (dati di poche ore): da Lui chat "Gli scrivi per chiudere" 117 views, 5,0 s, ER 0% | Amare vignette "Mette un like" 107 views, 3,9 s, ER 0% | Andare vignette "Ti scrive ogni tre giorni" ancora senza metriche.
- TikTok 01/01 (giorno prima): da Lui chat 738 views, 3,9 s | Amare 741 views, 3,1 s, 16 reazioni | Andare 668 views, 3,3 s, 1 condivisione. Tetto TikTok 670-760 views invariato.
- 31/12 maturati: da Lui vignette "Tre, due, uno" IG 155 views, 7,0 s | Andare chat "Aspetti i suoi auguri" IG 177 views, 7,0 s; TikTok 2,8 s.
- Formati Instagram (learn.py): vignette n=34 visione 6,8 s, ER mediano 1,03%, salv+cond 1,5; chat n=11 visione 6,5 s, ER 0,62%, salv+cond 0,9. La chat resta un po' sotto: IPOTESI (differenza piccola).
- Lettura: i due ultimi reel con piu' views (chat da Lui 29/12, vignette Amare 31/12) legano il gancio a un momento del calendario (buon anno, mezzanotte). IPOTESI, n=2.
- Commenti: ancora 0 su tutti i reel, su entrambi i canali.
- Errori Buffer: solo il vecchio carosello TikTok del 21/12 (problema noto di TikTok con le foto), oltre le 48 ore.
- Non disponibili da Buffer: visite al profilo, nuovi follower, percentuale di salti, curva di ritenzione, DM.
- Ricerca del giorno: pagina di Virlo sui video "explainer" di coppia (venditore, numeri propri non verificati, 942 video ott-nov 2026): ganci che promettono un "come fare" sopra i ganci di affermazione forte; testo a schermo nel primo fotogramma. Noi li usiamo gia' (promessa "alla fine, come..." + titolo dal frame 1). Fonte: https://virlo.ai/tiktok-ideas/relationships/explainers
### Variabile del giorno (UNA per reel)
- da Lui (vignette): trama "lista 3" (tre scene tagliate) (ultima vignette da Lui 31/12: prima e dopo). Riferimento: vignette da Lui 28/12 e 30/12 (6,8-7,2 s). Atteso: sopra 7 s.
- Amare (chat): trama "storia con colpo di scena" e per la prima volta il messaggio che "punge" e' di LEI (il test). Riferimento: chat da Lui 29/12 (9,1 s). Atteso: sopra 6,5 s.
- Andare (vignette): trama "cosa direbbe un'amica" (ultima vignette Andare 01/01: prima e dopo). Riferimento: Andare 30/12 (5,0 s). Atteso: sopra 5,5 s.
### Ganci (5 per video)
da Lui: "Ricordi i baci. Hai dimenticato i silenzi." SCELTO (contrasto, riconoscimento immediato) | "Lo ricordi perfetto. Non lo era." | "Il cervello ha fatto il trailer. Il film era un altro." | "Ti manca Parigi. Non chi ti lasciava sola a cena." | "Perché adesso lo ricordi migliore?" (domanda, scartato)
Amare: "Lo metti alla prova. Lui passa. Tu ti arrabbi." SCELTO (paradosso) | "Esci con Marco. Occhiolino. E aspetti la scenata." | "Volevi che fosse geloso. Ha detto: divertiti." | "Non e' un test. E' paura." (schema Non e' X, riserva) | "Perché lo metti alla prova?" (domanda, scartato)
Andare: "Il gentile ti annoia. Chi sparisce ti accende." SCELTO (paradosso, due poli) | "Ti batte il cuore. Non e' amore: e' allarme." | "Tre ore senza risposta. E lo chiami amore." | "Farfalle nello stomaco? Forse e' ansia." | "Con lui sei in pace o in allerta?" (domanda, scartato)
### Controllo
- Durate ffprobe sul -cop: da Lui 31,1 s, Amare 31,8 s, Andare 31,9 s (prime versioni dal foglio 36,3 / 35,4 / 35,0 s: tagliate parole, voce sempre 1.1). 1080x1920 h264+aac; picco -1,8 / -1,6 / -1,8 dBFS. Fogli e un fotogramma ogni 2,6 s guardati; copertine a piena grandezza e a 270 px. Voce non ascoltata: controllati testo, velocita' e livelli.
- Corretti: sveglia sopra il telefono e biglietto del consiglio col testo spezzato (da Lui), elenco dei test sopra la mano di lei e chat finale col primo messaggio tagliato (Amare), lei sopra la mano dell'amica e quaderno col testo troppo piccolo (Andare); in copertina polaroid sopra la pillola (da Lui), primo messaggio tagliato (Amare), cuori sopra il titolo e copertina troppo simile a quella di ieri (Andare: ora lui gentile coi fiori e lei sul telefono).
- Promessa del gancio mantenuta: da Lui "come ricordarlo intero" -> scrivi le scene tagliate e rileggile; Amare "la frase giusta" -> "mi servirebbe sentirmi importante"; Andare "come distinguerli" -> "pace o allerta?".
- Promesse Segui del 01/01 mantenute oggi (perche' lo ricordi migliore, perche' lo metti alla prova, ansia scambiata per amore). Da mantenere domani (03/01: chat Andare, vignette da Lui e Amare): da Lui = perche' la domenica ti manca di piu'; Amare = perche' un ok secco ti rovina la sera; Andare (chat) = perche' rispondi subito e lui ci mette ore.
- ig-human: 0 artefatti su copioni e didascalie; segnala frasi di lunghezza uniforme nei copioni (voluto per Paola) e VOICE/SPECIFICITY bassi (controllo tarato sull'inglese, numeri in lettere per regola di Marco). ig-caption: segnala "nessuna richiesta" perche' non legge l'italiano; struttura secondo le regole di Marco.
- Punteggi interni: da Lui 84, Amare 85, Andare 83.
### Programmazione
Buffer (verificati nella risposta: canale, orario, durata 31,1 / 31,8 / 31,9 s, thumbnailOffset 100, etichetta IA true su Instagram e TikTok, TikTok isBrandOrganic true):
09:00 da Lui (vignette) IG 6b3896e15491fab3508e9640 / TT 6b3896f285d68a419c9f4491 | 15:00 Amare (chat) IG 6b3896e27dc5efb273a593c2 / TT 6b3896f357624d7ef72b19ab | 20:00 Andare (vignette) IG 6b3896e25871fb99d5d519b6 / TT 6b3896f36f411e80c7e40f95. Primo commento da incollare a mano (testi in queue.json).
