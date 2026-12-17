# Diario di apprendimento WEBORA (aggiornare ogni mattina)
- 2026-12-07: avvio. Primi 3 video: 002 (prezzo, 31 s, ore 8:00), 003 (solo social vs sito, 32 s, ore 13:00), 001 (offerta completa, 53 s, ore 19:00). Nessun dato ancora.
  Nessun dato di partenza: si impara solo dai video di WEBORA (weborastore.it).
- 2026-12-07: test A/B invito a meta' video: 003b (con adesivo a meta') alle 13:00 contro 002 (solo CTA finale) alle 8:00. Confronto ancora da fare quando ci sono i dati.
- 2026-12-07: PROVA VOCE. make.py ora ha --voice (voce italiana sintetica Piper 'paola', campo "say" per scena). Il video delle 19:00 (001) e' stato sostituito con la versione con voce. Nessun dato ancora: confrontare con 002/003b (senza voce) quando ci sono metriche. Prima di estendere ai video dei prossimi giorni, Marco deve ascoltare e dire se la voce va bene.
- 2026-12-07 (sera): la voce sintetica e' stata riservata a Libera di Amare; il video delle 19:00 (001) e' tornato alla versione senza voce. Il file 001-anteprima-gratis-voce.mp4 resta in videos/ ma non e' usato.
- 2026-12-07 (sera): richiesta di Marco per WEBORA: video piu' dinamici (nuovi fx per scena: shake, flash, burst; ingressi da lati alternati) e studio quotidiano dei reel virali della stessa nicchia (webora/virali.md) prima di creare. Parte dalla prossima routine. I 3 video di oggi restano quelli gia' programmati. Nessun dato per valutare l'effetto: ipotesi.
- 2026-12-07: il video delle 19:00 (001) e' stato sostituito con la versione dinamica (fx shake, flash, burst), senza voce. 002 e 003b erano gia' usciti.
- 2026-12-07 (pomeriggio): voce maschile italiana 'Nicola' (Kokoro, 1.15) scelta da Marco per WEBORA; il video delle 19:00 (001) e' la versione dinamica con voce. D'ora in poi ogni video WEBORA ha 'say' per scena con grammatica e punteggiatura complete. Nessun dato per valutare l'effetto: ipotesi.
- 2026-12-08: Marco cambia il contenuto: ogni video diventa una curiosita' digitale utile per titolari di PMI, con CTA a parola chiave da commentare per ricevere una risorsa (checklist) in privato. Regole in AGENTE.md sezione 0. Parte dalla routine delle 05:17 del 08/12. I video gia' programmati restano. Nessun dato: ipotesi.
- 2026-12-08 (routine): DATI 07/12: 002 views 1, 003b views 2, 001 views 0; commenti 0 ovunque; tempo medio di visione 15,5 s (002), 4,0 s (003b), 6,6 s (001, 53 s). Numeri troppo piccoli: nessuna conclusione, solo ipotesi. Confronto ANTEPRIMA vs parola chiave: impossibile (i nuovi video non sono ancora usciti).
  VIRALI: vedi virali.md (schemi CTA a parola chiave, fonti di parte).
  OGGI: 3 curiosita' verificate su fonti ufficiali. 004 RECENSIONI (08:00) fonte support.google.com/business/answer/16816815 e /7035772; 005 ORARI (13:00) fonte .../6303076 e /15300403; 006 WHATSAPP (19:00) fonte faq.whatsapp.com/1791149784551042 e whatsappbusiness.com (benvenuto/assenza: solo la pagina funzioni, procedura non verificata, nel video non descritta).
  Ganci scartati: 004 "Perdi recensioni perche' non hai questo link" (claim non dimostrabile), "Una cosa vietata che fanno molti negozi", "Come chiedere una recensione in 10 secondi"; 005 "Un orario sbagliato su Google ti costa clienti" (claim non dimostrabile), "Festivi: Google vuole che confermi gli orari"; 006 "Smetti di rispondere sempre uguale".
  Variabile testata: formato curiosita' + parola chiave (al posto di ANTEPRIMA); thumbnail costante a 2000 ms (gancio). Ritmo: 12 scene in ~35 s (circa 0,34 scene/s, sotto la regola di 14-18: il parlato in italiano non regge scene piu' brevi senza tagliare la voce; da migliorare riducendo le parole). fx: shake/flash/burst su 11 scene su 12. Voce Nicola, nessun avviso di voce lunga.
  LIMITE: Buffer piano gratuito non accetta firstComment: la domanda al pubblico non e' programmata. Marco puo' scriverla a mano come primo commento (proposte: 004 "Hai gia' il link per le recensioni sul banco o sullo scontrino?"; 005 "Chiudi a Natale o resti aperto?"; 006 "Qual e' la domanda che ti fanno piu' spesso su Uozzap?").

## 2026-12-09 (routine 05:17, PRIMA ESECUZIONE dopo le direttive A-O e i moduli J-N: video pilota)
### Dati (onesta')
6 reel pubblicati (07-08/12): visualizzazioni 0-4, copertura 0-3, 0 like, 0 commenti, 0 salvataggi, 0 condivisioni. Tempo medio di visione: 004 15,8 s, 005 11,9 s, 006 16,9 s (su 35-36 s), 001 9,7 s, 002 15,5 s, 003b 5,0 s. Campione troppo piccolo: nessuna conclusione, ER mediano 0%. Confronto ANTEPRIMA vs parola chiave (K10): 0 commenti da entrambe le parti, non valutabile. Buffer non fornisce visite al profilo, nuovi follower, completamento, quota non follower: colonne aggiunte a metrics.csv e lasciate vuote.
### Pilota N11 (fasi A-C)
A Analisi: motore webora/make.py + engine.html (spec JSON, prop HTML, voce Nicola, musica sintetizzata); motore2 sperimentale non legato agli spec; palette vecchia blu/nero non di brand; adesivo parola chiave in basso a destra (sotto i pulsanti di Instagram); prima scena che parte vuota per ~0,3 s; tutte le scene con lo stesso schema testo+icona.
B Cosa c'e'/manca/duplicato: c'erano voce, fx, ritmo, risorse, PLAYBOOK, virali; mancavano audience.md, lab.md, prop narrative (notifiche, quiz, codici, recensioni, orologio), musica variabile, ducking, aree sicure; duplicato: due motori (si tiene make.py come motore di produzione).
C Piano: evolvere make.py/engine.html (vedi STILE.md 09/12), creare audience.md e lab.md, registrare in queue.json i campi K8/N2/N6/J11, mappe di retention qui.
### Variabile testata oggi
Apertura "specchio" con oggetto diverso (E2 in lab.md) + thumbnail per tipo (E3). Atteso: tempo medio di visione sopra 12-17 s. Non e' un test pulito: cambiano anche palette, durata (42-44 s) e CTA. Lo dichiaro.
### Ganci (5 per video, voto 0-12 sui 6 criteri di LEARNING.md) e scelta
007: "Un contatto ti scrive: mi rimandi il codice?" (11, SCELTO) | "Il messaggio piu' pericoloso del tuo Uozzap e' gentile" (8) | "Il tuo account vale sei cifre" (8) | "Ti hanno mai chiesto un codice per sbaglio?" (9) | "Non crederesti mai quanto e' facile perdere Uozzap" (5, vago).
008: "Tu lo guardi dal computer. E Google?" (10, SCELTO dopo correzione) | "Google guarda il tuo sito. Ma da dove?" (9, prima versione) | "Computer o telefono? Google ha scelto" (8) | "Il tuo sito e' perfetto. Sul computer." (8) | "Mito: Google guarda il sito come te" (7).
009: "Ore 23. Una recensione da una stella." (11, SCELTO) | "La risposta che ti costa piu' della recensione" (8) | "Rispondere a caldo? Leggi qui" (7) | "POV: hai appena letto una recensione cattiva" (9) | "Quale risposta scegli, A o B?" (7).

#### Visual Retention Map 007-codice-uozzap (42.1 s, mood tense)
| t (s) | inquadratura/sfondo | azione e movimento elementi | camera | testo a schermo | grafica | suoni | voce |
|---|---|---|---|---|---|---|---|
| 0.0-3.1 | sfondo k | prop sms, nessuna (gancio gia' visibile al frame 1), fx shake | zoom lento in + colpo di zoom | Un contatto ti scrive: [«mi rimandi il codice?»] | sms | whoosh + doppio bip notifica | Un contatto ti scrive: mi rimandi il codice? |
| 3.1-5.8 | sfondo w | prop code, ingresso da destra | zoom lento out + colpo di zoom | Sei cifre. Sembra [niente.] | code | whoosh + tick per cifra | Sei cifre. Sembra niente. |
| 5.8-8.4 | sfondo r | prop big, ingresso da sinistra, fx flash | zoom lento in + colpo di zoom | È la [chiave] del tuo account | big | whoosh + thud | Invece, è la chiave del tuo account. |
| 8.4-10.8 | sfondo w | prop ban, ingresso da destra, fx shake | zoom lento out + colpo di zoom | Lo mandi, e ti [rubano] l'account | ban | whoosh + thud timbro | Lo mandi, e ti rubano l'account. |
| 10.8-13.8 | sfondo k | prop sms, ingresso da destra | zoom lento in + colpo di zoom | E scrivono ai [tuoi contatti] | sms | whoosh + doppio bip notifica | Poi scrivono ai tuoi contatti, col tuo nome. |
| 13.8-17.1 | sfondo l | prop comment, ingresso da sinistra, fx burst, adesivo Commenta SICUREZZA: ti mando la guida | zoom lento out + colpo di zoom | La guida anti furto te la mando io | comment | whoosh + din + din | La guida completa? Commenta sicurezza. |
| 17.1-19.4 | sfondo v | prop big, ingresso da destra, fx flash | zoom lento in + colpo di zoom | Ma allora, [come ti difendi?] | big | whoosh + thud | Ma allora, come ti difendi? |
| 19.4-22.4 | sfondo w | prop code, ingresso da destra | zoom lento out + colpo di zoom | [1] Il codice [non si manda.] Mai. | code | whoosh + tick per cifra | Uno. Il codice non si manda. Mai. |
| 22.4-25.5 | sfondo l | prop code, ingresso da sinistra, fx burst | zoom lento in + colpo di zoom | [2] Attiva la [verifica in due passaggi] | code | whoosh + tick per cifra + din | Due. Attiva la verifica in due passaggi. |
| 25.5-29.2 | sfondo v | prop list, ingresso da destra | zoom lento out + colpo di zoom | La trovi nelle [impostazioni] | list | whoosh + blip per voce | È nelle impostazioni. Scegli un PIN solo tuo. |
| 29.2-32.0 | sfondo k | prop chat, ingresso da destra, fx flash | zoom lento in + colpo di zoom | [3] Dubbi? [Chiamalo.] | chat | whoosh + 2 blip | Tre. Hai un dubbio? Chiamalo. |
| 32.0-35.2 | sfondo r | prop checklist, ingresso da sinistra, fx shake | zoom lento out + colpo di zoom | Se succede: [avvisa] e denuncia | checklist | whoosh + blip per voce | Se succede, avvisa i contatti, e fai denuncia. |
| 35.2-38.9 | sfondo v | prop list, ingresso da destra, fx burst, adesivo Commenta SICUREZZA: ti mando la guida | zoom lento in + colpo di zoom | [Mandalo] a un collega | list | whoosh + blip per voce + din | Mandalo a un collega. E commenta sicurezza. |
| 38.9-42.1 | sfondo k | prop code, ingresso da destra | zoom lento out + colpo di zoom | La prossima volta: [«il codice? No.»] | code | whoosh + tick per cifra | Così, se ti chiedono il codice, sai cosa dire. |

#### Visual Retention Map 008-google-dal-telefono (42.4 s, mood bright)
| t (s) | inquadratura/sfondo | azione e movimento elementi | camera | testo a schermo | grafica | suoni | voce |
|---|---|---|---|---|---|---|---|
| 0.0-3.0 | sfondo l | prop devices, nessuna (gancio gia' visibile al frame 1) | zoom lento in + colpo di zoom | Google guarda il tuo sito. [Ma da dove?] | devices | whoosh + whoosh lente + din | Google guarda il tuo sito. Ma da dove? |
| 3.0-6.0 | sfondo w | prop quiz, ingresso da destra | zoom lento out + colpo di zoom | [A] computer o [B] telefono? | quiz | whoosh + 3 tick + din | Computer, o telefono? |
| 6.0-9.1 | sfondo v | prop big, ingresso da sinistra, fx flash | zoom lento in + colpo di zoom | Il [telefono.] Si chiama mobile first. | big | whoosh + thud | Il telefono. Si chiama mobile first. |
| 9.1-13.3 | sfondo k | prop devices, ingresso da destra | zoom lento out + colpo di zoom | Google usa la [versione da telefono] | devices | whoosh + whoosh lente + din | Google usa la versione da telefono. Anche per posizionarti. |
| 13.3-16.6 | sfondo r | prop checklist, ingresso da destra, fx shake | zoom lento in + colpo di zoom | Se lì [manca qualcosa]... | checklist | whoosh + blip per voce | Se lì manca qualcosa, Google rischia di non vederlo. |
| 16.6-20.0 | sfondo v | prop comment, ingresso da sinistra, fx burst, adesivo Commenta MOBILE: ti mando la checklist | zoom lento out + colpo di zoom | La checklist completa te la mando | comment | whoosh + din + din | La checklist completa? Commenta mobile. |
| 20.0-23.0 | sfondo w | prop big, ingresso da destra, fx flash | zoom lento in + colpo di zoom | Controlla [tre cose,] dal telefono | big | whoosh + thud | Controlla tre cose. Dal telefono. |
| 23.0-26.1 | sfondo l | prop list, ingresso da destra | zoom lento out + colpo di zoom | [1] Stessi [contenuti] | list | whoosh + blip per voce | Uno. Stessi contenuti del computer. |
| 26.1-28.3 | sfondo v | prop list, ingresso da sinistra | zoom lento in + colpo di zoom | [2] Stessi [titoli] | list | whoosh + blip per voce | Due. Stessi titoli. |
| 28.3-32.0 | sfondo w | prop checklist, ingresso da destra, fx shake | zoom lento out + colpo di zoom | [3] Niente di [nascosto] dietro un tocco | checklist | whoosh + blip per voce | Tre. Niente contenuti nascosti dietro un tocco. |
| 32.0-35.2 | sfondo k | prop devices, ingresso da destra, fx burst | zoom lento in + colpo di zoom | Prova ora: apri il sito [dal telefono] | devices | whoosh + whoosh lente + din + din | Prova ora. Apri il sito dal telefono. |
| 35.2-38.6 | sfondo v | prop list, ingresso da sinistra, adesivo Commenta MOBILE: ti mando la checklist | zoom lento out + colpo di zoom | [Salvalo] e seguimi | list | whoosh + blip per voce | Salvalo, e seguimi. Un trucco al giorno. |
| 38.6-42.4 | sfondo l | prop quiz, ingresso da destra | zoom lento in + colpo di zoom | Google ti guarda [dal telefono.] E tu? | quiz | whoosh + 3 tick + din | Google ti guarda dal telefono. E tu, da dove guardi? |

#### Visual Retention Map 009-recensione-una-stella (44.3 s, mood warm)
| t (s) | inquadratura/sfondo | azione e movimento elementi | camera | testo a schermo | grafica | suoni | voce |
|---|---|---|---|---|---|---|---|
| 0.0-3.6 | sfondo k | prop clock, nessuna (gancio gia' visibile al frame 1), fx shake | zoom lento in + colpo di zoom | Ore 23. Una recensione da [una stella.] | clock | whoosh + ticchettio | Undici di sera. Una recensione da una stella. |
| 3.6-6.0 | sfondo w | prop review, ingresso da destra | zoom lento out + colpo di zoom | E ti viene da [rispondere subito] | review | whoosh + blip + bip risposta | Ti viene da rispondere subito. |
| 6.0-9.1 | sfondo r | prop review, ingresso da sinistra, fx flash | zoom lento in + colpo di zoom | [Fermo.] La risposta la leggono tutti. | review | whoosh + blip + bip risposta | Fermo. La risposta la leggono tutti. |
| 9.1-12.5 | sfondo v | prop big, ingresso da destra | zoom lento out + colpo di zoom | È [pubblica.] E chi ha scritto [viene avvisato.] | big | whoosh + thud | È pubblica. E chi ha scritto, viene avvisato. |
| 12.5-15.7 | sfondo l | prop quiz, ingresso da destra | zoom lento in + colpo di zoom | Difenderti, o [la calma?] | quiz | whoosh + 3 tick + din | Cosa conviene? Difenderti, o la calma? |
| 15.7-19.8 | sfondo k | prop chat, ingresso da sinistra, fx burst, adesivo Scrivimi RISPOSTE in DM | zoom lento out + colpo di zoom | Ti mando [5 risposte pronte] | chat | whoosh + 2 blip + din | Cinque risposte pronte? Scrivimi risposte in DM. |
| 19.8-23.0 | sfondo w | prop big, ingresso da destra, fx flash | zoom lento in + colpo di zoom | Le regole le dà [Google] | big | whoosh + thud | Le regole le dà Google. Eccone quattro. |
| 23.0-25.8 | sfondo v | prop checklist, ingresso da destra | zoom lento out + colpo di zoom | [1] Niente [attacchi personali] | checklist | whoosh + blip per voce | Uno. Niente attacchi personali. |
| 25.8-28.6 | sfondo l | prop list, ingresso da sinistra | zoom lento in + colpo di zoom | [2] Sii [onesto] sui limiti | list | whoosh + blip per voce | Due. Sii onesto sui tuoi limiti. |
| 28.6-31.3 | sfondo w | prop review, ingresso da destra | zoom lento out + colpo di zoom | [3] Scusati, se è [giusto] | review | whoosh + blip + bip risposta | Tre. Scusati, quando è giusto. |
| 31.3-34.5 | sfondo k | prop clock, ingresso da destra, fx flash | zoom lento in + colpo di zoom | [4] Rispondi [presto,] a mente fredda | clock | whoosh + ticchettio | Quattro. Rispondi presto, ma a mente fredda. |
| 34.5-37.0 | sfondo v | prop review, ingresso da sinistra, fx burst | zoom lento out + colpo di zoom | Chi legge dopo vede che [rispondi] | review | whoosh + blip + bip risposta + din | Chi legge dopo, vede che rispondi. |
| 37.0-40.9 | sfondo l | prop chat, ingresso da destra, adesivo Scrivimi RISPOSTE in DM | zoom lento in + colpo di zoom | [Scrivimi RISPOSTE] in DM | chat | whoosh + 2 blip | Scrivimi risposte in DM. E se ti serve, un like. |
| 40.9-44.3 | sfondo k | prop clock, ingresso da destra | zoom lento out + colpo di zoom | La prossima, alle 23, [non ti rovina la notte] | clock | whoosh + ticchettio | Così, la stella delle undici non ti rovina la notte. |

(mappa 008 aggiornata dopo la correzione: scena 1 "Tu lo guardi dal computer. E Google?" 3,3 s, scena 11 con sticker "come un cliente" 4,0 s; totale 43,5 s)

### Retention Doctor (L3), segmento per segmento in sintesi
007: 0-3 s vede la notifica del "fornitore", sente la domanda, curiosita' "e allora?"; 3-11 s scopre che il codice e' la chiave e che il ladro scrive ai contatti (paura, motivo per restare: come difendermi); 14-16 s risorsa; 16-31 s tre azioni numerate (micro-ricompense); 31-35 s cosa fare se succede; finale ad anello sul codice protetto. Punti deboli trovati e corretti: primo fotogramma vuoto (pre-roll), bolle della chat illeggibili (testo bianco), parlato troppo lungo (accorciato). Rischio abbandono residuo: scena "impostazioni" (lista statica 3,7 s).
008: 0-6 s quiz computer/telefono (open loop), 6-9 s rivelazione, 9-16 s perche' conta, 16-19 s risorsa, 19-31 s tre controlli, 31-35 s azione concreta, finale col quiz ripetuto. Debole: emozione bassa e scena "stessi titoli" vuota -> gancio reso specchio, lista ridotta. Rischio residuo: tono piu' tecnico.
009: 0-3,6 s l'ora e la stella (identificazione), 3,6-10 s la risposta arrabbiata fermata da STOP (svolta), 10-17 s quiz "difenderti o calma", 17-21 s risorsa in DM, 21-34 s quattro regole di Google, 34-37 s ricompensa (chi legge vede che rispondi), finale ad anello alle 23. Debole: lunghezza 44 s; tenuta da verificare con i dati.

### Report per video (N10)
- 007 SICUREZZA 08:00: 1 obiettivo: proteggere l'account di lavoro, portare commenti e condivisioni; 2 titolari su WhatsApp; 3 gancio-situazione (notifica di un contatto) perche' e' il momento esatto del rischio; 4 paura -> sollievo; 5 storia + 3 passi numerati + cosa fare se succede + anello; 6 notte viola, telefono, caselle del codice rosse/verdi, rosso per l'allarme; 7 open loop "come ti difendi?", passi numerati, risorsa a meta'; 8 alto (avvisare un collega); 9 87/100; 10 primo frame vuoto, bolle illeggibili, voce lunga -> corretti; 11 prossimo: stesso schema "situazione specchio" su un altro rischio (email/Instagram).
- 008 MOBILE 13:00: 1 far capire il mobile-first e far controllare il sito; 2 titolari con sito; 3 contrasto + quiz per coinvolgere; 4 sorpresa; 5 quiz -> rivelazione -> 3 controlli -> anello col quiz; 6 lavanda/viola, lente che salta; 7 quiz e countdown; 8 medio; 9 80/100 (77 al primo giro); 10 gancio poco emotivo e scena vuota -> corretti; 11 testare un gancio con il cliente che cerca dal telefono.
- 009 RISPOSTE 19:00: 1 insegnare a rispondere alle negative; 2 titolari con recensioni Google; 3 ora + stella = momento riconoscibile; 4 identificazione/tensione -> calma; 5 situazione, svolta, quiz, 4 regole, payoff, anello; 6 orologio, recensione, risposta che si scrive; 7 STOP sulla risposta arrabbiata come pattern interrupt; 8 alto; 9 87/100; 10 parlato lungo -> accorciato; recensione etichettata "(esempio)"; 11 confrontare CTA in DM vs commento.

### Ispezione tecnica (N7) e controllo visivo (M12)
Letti con Read 15-16 fotogrammi per video (contact sheet: 0,1 s, 70% di ogni scena, finale) e i 3 fotogrammi thumbnail a piena risoluzione. Testi leggibili e dentro le aree sicure (testo da y=112, oggetti fino a y=1020, adesivo a y=960 a sinistra). Voce Nicola sopra la base: differenza p85-p15 dei livelli ~17 dB (007), ~14 dB (008), ~17 dB (009); max -2,3/-2,7 dB, nessun clipping. Nessun "ATTENZIONE voce piu lunga" nel render finale. Ancora statico: le liste (spunte una alla volta ma cartellino fermo) e la scena "impostazioni" del 007; domani: lista con evidenziatore che scorre e numeri animati.
### Confronto con ieri (M13)
Piu' dinamico: primo fotogramma diverso per ogni video (notifica, computer/telefono, orologio), 6 oggetti animati nuovi, suoni legati alle azioni, musica diversa per video. Ancora uguale: struttura testo in alto + oggetto al centro in tutte le scene; domani provo una scena a tutto schermo (testo gigante senza oggetto) come pattern interrupt.

### Audit dei moduli (N11)
| Modulo | Stato | Implementazione verificata | Problemi |
|---|---|---|---|
| Strategia virale (J) | Implementato ma non verificato | ganci x5, share_reason, qc, hashtag ruotati in queue.json | nessun dato di reach per verificarne l'effetto |
| Audience Intelligence (K) | Parzialmente implementato | audience.md creato (nicchia, pubblico, cluster, interest graph, salute) | competitor su Instagram non leggibili senza login |
| Trend Radar (L1) | Implementato e verificato | 3 opportunita' con punteggio e URL in audience.md | fonti di tendenza di parte (vendor) |
| Creative Testing (L2) | Implementato ma non verificato | lab.md con E1-E3 e alternative A/B/C | test non a variabile singola oggi (dichiarato) |
| Retention Doctor (L3) | Implementato e verificato | correzioni concrete prima/dopo il render (sopra) | - |
| Follower Conversion (L4) | Parzialmente implementato | sezione Conversione + proposta bio | Buffer non da' visite al profilo ne' follower |
| Self-Learning (L5) | Implementato ma non verificato | metrics.csv con colonne nuove, learn.py eseguito | dati quasi zero |
| Viral Visual Engine (M) | Implementato e verificato | 6 prop nuove, suoni, mood, aree sicure, render controllato | liste ancora statiche |
| Emotional Trigger (N2) | Implementato e verificato | campo "emozione" in queue.json per 3 video | - |
| Storytelling (N3) | Implementato e verificato | open loop + micro-ricompense + anello in tutti e 3 | - |
| Shareability (N5) | Implementato ma non verificato | share_reason + CTA "mandalo a un collega" (007) | nessun dato sends |
| Video Scoring (N6) | Implementato e verificato | 87 / 80 / 87, 008 rigenerato dopo 77 | valutazione interna, non previsione |
| Technical Inspection (N7) | Implementato e verificato | fotogrammi letti, livelli audio misurati | - |
### Limiti di oggi
upload_asset di Buffer rifiutato (permessi del connettore): i post usano l'URL raw di GitHub come nei giorni scorsi, funziona. firstComment non disponibile (piano gratuito): proposte nel campo primo_commento di queue.json. Pagine faq.whatsapp.com non leggibili dallo strumento: per il percorso del menu uso Altroconsumo (agg. 08/2026) e nel video non mostro il passaggio "Account".

## 10/12/2026 - video 010-012 (regole fisse di Marco del 10/12: tre ganci + risorsa al secondo 15)
### Dati (Buffer, aggiornati 10/12 01:18 UTC)
- 007 SICUREZZA (08:00 del 09/12): 106 visualizzazioni, reach 102, tempo medio 3,6 s su 42 s. Unico video con distribuzione vera.
- 008 MOBILE: 3 visualizzazioni, 10 s di media. 009 RISPOSTE: 0 visualizzazioni (dati di meno di 8 ore). 001-006: 0-6 visualizzazioni.
- 0 like, 0 commenti, 0 salvataggi, 0 condivisioni su tutti i 9 video. Buffer non da' visite al profilo ne' nuovi follower: non stimati.
- Lettura: 007 e' stato mostrato a ~100 persone ma quasi tutte sono andate via entro 4 s. Il gancio-situazione ha "vinto" la distribuzione, non la tenuta. n=1: ipotesi.
### Virali (virali.md 10/12)
Gancio scritto e detto dal fotogramma 1; "micro-mistero" nei primi 2 s risolto nei 5 dopo (newengen.com); CTA a parola chiave verso DM (blog.mean.ceo). Nessuna fonte su ri-ganci a meta' video: i tre ganci sono regola di Marco.
### Decisione e variabile testata
- UNA variabile rispetto al migliore (007): la STRUTTURA a tre ganci (0-2, 7-8, 11-12 s) con risorsa al 15 s. 010 tiene lo stesso filone di 007 (sicurezza, gancio-situazione) per isolare la variabile; 011 e 012 la applicano a filoni diversi.
- Risultato atteso: tempo medio di visione sopra 3,6 s (meta' sopra 6 s) su 010; se 010 ha reach simile a 007 e visione piu' lunga, la struttura a tre ganci diventa INDICATIVA.
### Ganci (5 per video, voto 0-12 sui 6 criteri di LEARNING.md)
- 010: [POV] "«Sono Google: la tua scheda scade»" 11 (scelto) | [errore] "Stai per dare la carta a un finto Google" 9 | [mito] "Google non ti chiama per farti pagare" 8 | [domanda] "Paghi per stare su Google?" 7 | [A/B] "Paghi o riattacchi?" 7.
- 011: [domanda scomoda] "Uno sconosciuto cambia la tua scheda Google?" 10 (scelto) | [errore] "Hai 4 giorni e non lo sai" 9 | [POV] "Martedi', 09:15: un'email che non apri" 8 | [mito] "La scheda la modifichi solo tu? No." 8 | [A/B] "Accetti o rifiuti?" 6.
- 012: [A/B] "Numero scritto, o link WhatsApp?" 10 (scelto) | [gesto nascosto] "Il cliente copia il tuo numero... e si ferma" 9 | [errore] "Il tuo numero in bio fa fatica" 7 | [POV] "Sabato 18:30, vuole prenotare" 8 | [mito] "Serve salvare il numero? No." 8.
- Ganci 2 e 3 = escalation della stessa storia (vedi queue.json "ganci" con i secondi).
### Fonti verificate oggi
- Google, chiamate automatiche: https://support.google.com/business/answer/7690269 ("Google will never ask for payment, credit card information, or account passwords")
- Google, chiamate fraudolente: https://support.google.com/business/answer/6212928 ("If someone calls you pretending to be from Google, hang up")
- Blog Google 2022: https://blog.google/technology/safety-security/protecting-small-businesses-from-scammers/ ("a service we provide for free"; "When in doubt, hang up")
- Google, aggiornamenti di Google: https://support.google.com/business/answer/3480441 (4 giorni; pubblicazione automatica se confermata da info pubbliche come il sito; "Blue: Shows info changed by Google")
- WhatsApp click to chat: https://whatsapp.com/faq/en/general/26000030 (faq.whatsapp.com non leggibile dallo strumento)
### Controllo qualita'
- Render con --voice, nessun "ATTENZIONE voce"; durate 41,4 / 42,6 / 45,0 s; 720x1280 con audio; voce sopra la base (p85-p15 ~13-15 dB, max -1,3 dBFS).
- Fotogrammi a 1 fps letti per tutti e tre: ganci a 0 / 7,8 / 11,0 s (010), 0 / 7,8 / 11,2 s (011), 0 / 7,2 / 11,0 s (012); risorsa a 15,4 s in tutti. Corretto prima del render: in 010 la prop "free" faceva uscire la scritta dal cerchio -> sostituita con "big GRATIS"; in 011 "decide Google" -> "puo' decidere Google" (la fonte dice "may").
- Punteggi: 010 88, 011 82, 012 81.
- Copertine (tools/thumb.py webora-010/011/012): telefono che squilla + NON E' GOOGLE (indigo scuro); 4 GIORNI + scheda con campo blu (lavanda chiara); UN TOCCO + chat con link wa.me (viola). Controllate a piena grandezza e a 270 px; corretti sovrapposizioni del calendario e dei cerchi di tocco.
- Buffer: 010 -> 6b1a2ad1daef79825d7a9cf0 (08:00), 011 -> 6b1a2adcc0e3979f17c6353a (13:00), 012 -> 6b1a2adceaf8fcd7aca48192 (19:00); isAiGenerated true verificato nella risposta. Primo commento da incollare a mano (piano gratuito).

## 10/12 sera - cambio di focus deciso da Marco
Marco: "DEVI CAMBIARE FOCUS. NON e' INTERESSANTE." Nuovo focus dal 11/12: nicchia money maker, ogni giorno un metodo per fare soldi nel modo piu' economico, veloce e facile, stra curioso, tre ganci. Regole fisse mantenute (ipotesi: Marco non ha risposto su questo punto). Aggiornati il prompt della pianificata, AGENTE.md (0-BIS) e PLAYBOOK.md.

## 10/12 tardi - stile veloce + CTA nuove (Marco)
Marco: "devi essere piu' veloce, dinamico, vedi automation Lumi. CTA: segui e salva, e commenta ANTEPRIMA nel mezzo per ricevere un'anteprima del sito web per l'azienda". Creato webora/fast.py e il video modello 000-modello-veloce-volo (rimborso per volo in ritardo, fonte https://europa.eu/youreurope/citizens/travel/passenger-rights/air/index_it.htm). Aggiornato il prompt della pianificata.
- Marco: l'anteprima gratis e' fuori contesto. CTA nuove: SEGUIMI per risparmiare o fare soldi nel mezzo, in chiusura SALVA + SEGUIMI ogni giorno un nuovo metodo. Modello rigenerato (31,0 s, seguimi a 10,4 s).
- Marco: gancio fisso "<importo> facili?" (es. 600 euro facili?) per ogni idea. Modello rigenerato (32,7 s; 600 € FACILI? a 0 s, seguimi a 12,2 s). Prompt della pianificata aggiornato.

## 11/12/2026 - video 013-015 (primo giorno MONEY MAKER, motore fast.py)
### Dati (Buffer, aggiornati 10/12 22:18 UTC)
- 010 CHIAMATA (08:00 del 10/12): 46 visualizzazioni, reach 42, tempo medio 4,7 s su 41 s (meglio di 007: 3,6 s). 011: 3 visualizzazioni, 3,3 s. 012: 3 visualizzazioni, 3,1 s. 0 like/commenti/salvataggi/condivisioni su tutti i 12 video.
- Lettura: il filone sicurezza (007, 010) e' ancora l'unico con distribuzione; la struttura a tre ganci ha alzato un po' la visione (4,7 contro 3,6 s) ma n=1: ipotesi. Nessun video money maker ancora uscito: il confronto vecchi/nuovi parte da domani. Buffer non da' visite al profilo ne' nuovi follower: non stimati.
### Virali (virali.md 11/12)
Gancio con una cifra precisa o un errore con nome, non una promessa di risultato; cifre concrete a schermo; CTA "salva" ripetuta in didascalia (creatorhouse.app, smmcompare.com, flowshorts.app: blog di vendor, schemi non dati).
### Decisione e variabile testata
- Formato fisso di Marco (gancio "<importo> € facili?", seguimi a 10-11 s, salva + seguimi in chiusura, fast.py). Oggi la variabile tra i tre video e' il FILONE: detrazione (013, risparmio), lavoretto in regola (014, guadagno), bonus ufficiale (015). Stessa struttura, durata 33-34 s, 12 scene.
- Risultato atteso: tempo medio di visione sopra 4,7 s (il migliore, 010) su almeno uno dei tre; il filone con piu' reach/visione si replica entro 3 giorni.
### Ganci 2 e 3 (5 alternative per video, voto 0-12 sui criteri di LEARNING.md; scelti i migliori come escalation)
- 013: [rilancio] "Fino a 2.000 € l'anno, nel 730" 10 (scelto g2) | [trabocchetto] "Guadagni poco? Li recuperi lo stesso" 10 (scelto g3) | [scarsita'] "Solo i primi 4 anni" 8 | [errore] "Il 730 non lo fa da solo" 7 | [domanda] "Vivi ancora dai tuoi?" 6. Scartato "quasi nessuno li chiede": non verificabile.
- 014: [rilancio] "Fino a 5.000 € l'anno, esenti da tasse" 11 (g2) | [trabocchetto] "Da una sola famiglia? Max 2.500 €" 10 (g3) | [numero] "Otto euro netti l'ora" 8 | [mito] "Serve la partita IVA? No" 7 (scartato: vero solo per questi lavori, rischio di malinteso) | [domanda] "Fai ripetizioni in nero?" 6.
- 015: [condizione] "Mille euro dall'INPS, solo se la chiedi" 10 (g2) | [scadenza] "120 giorni, poi li perdi" 11 (g3) | [mito] "L'assegno unico non conta" 8 | [numero] "Uno per ogni figlio" 7 | [domanda] "Hai l'ISEE?" 5.
### Fonti verificate oggi (lette)
- Detrazione affitto giovani: https://www.money.it/detrazione-affitto-730-2026-istruzioni-importi-fino-2000-euro ("non puo' eccedere i 2.000 euro", "non puo' essere inferiore a 991,60 euro", rigo E71 cod. 4) e https://tg24.sky.it/economia/2026/02/07/bonus-affitto-2026-requisiti-come-richiederlo (20-31 anni, reddito fino a 15.493,71, "fino a 4 anni consecutivi", immobile diverso dalla residenza dei genitori). Incapienza: credito riconosciuto (money.it). Pagina Ipsoa non leggibile; Agenzia Entrate non letta oggi.
- Libretto Famiglia: scheda INPS (titoli da 10 euro, 8 al prestatore; 5.000 per prestatore, 10.000 per utilizzatore, 2.500 stessa coppia) e DL 50/2017 art. 54-bis c. 4 ("esenti da imposizione fiscale, non incidono sullo stato di disoccupato"); pagamento entro il 15 del mese dopo; avviso INPS per pensionati.
- Bonus nuovi nati: scheda INPS (1.000 euro una tantum, ISEE minorenni fino a 40.000 senza AUU, domanda "entro 120 giorni dalla data di nascita") e news INPS 28/04/2026 (nati 1/1-31/12/2026). Il prompt citava 60 giorni: la fonte dice 120, usato 120.
### Controllo qualita'
- Durate 34,0 / 33,4 / 33,0 s; 1080x1920 con audio; picco -1,3 / -1,4 / -1,5 dBFS; voce Nicola a 1.2 (fast.py, LEARNING 11/12), musica in ducking; durata scena = durata voce, nessuna parola tagliata.
- Tempi: gancio 2 a 3,7-3,9 s, gancio 3 a 7,1-7,2 s, SEGUIMI a 10,2 / 10,4 / 11,0 s, SALVA a 27,0 / 26,5 / 26,9 s, SEGUIMI ogni giorno un nuovo metodo subito dopo, chiusa ad anello.
- Corretto prima del render: la parola "RISPARMIARE" nella pillola verde usciva dallo schermo (anche nel modello 000): fast.py ora limita le parole in pillola a 800 px; notifica del telefono piu' grande e con testo dallo spec ("msg"). Nuovi disegni: house, stroller.
- Copertine: casa + chiave (indigo notte), buoni Libretto Famiglia (lavanda chiara), carrozzina + calendario 120 GIORNI (viola); controllate a piena grandezza e a 270 px; spostati i bollini che toccavano casa e ruote.
- Punteggi: 013 85, 014 84, 015 86. Onesta': importi dalle fonti, "fino a" e condizioni nella scena 2 e nei passi, limite detto in una frase.
- Buffer: 013 -> 6b1b7c61661563a3c2833007 (08:00), 014 -> 6b1b7c6c8bef3245b356eff6 (13:00), 015 -> 6b1b7c6d04d05f6a736d5708 (19:00); source -cop.mp4, thumbnailOffset 100 e isAiGenerated true verificati nella risposta. Primo commento da incollare a mano (piano gratuito).

## 12/12/2026 - video 016-018 (secondo giorno MONEY MAKER, fast.py)
### Dati (Buffer, aggiornati 11/12 21:18 UTC; i video del 11/12 hanno meno di 24 h)
- 013 AFFITTO UNDER 31 (08:00): 124 visualizzazioni, reach 117, 3 like (i primi in assoluto su WEBORA), ER 2,56%, tempo medio 5,95 s su 34 s: miglior video di sempre su reach, ER e visione.
- 015 BONUS NUOVI NATI (19:00): 60 visualizzazioni, reach 56, 3,97 s. 014 LIBRETTO FAMIGLIA (13:00): 20 visualizzazioni, 5,86 s. 0 commenti, salvataggi, condivisioni su tutti.
- Confronto (n=3 per gruppo, solo ipotesi): money maker reach media 64, visione 5,3 s; ultimi 3 vecchi (010-012) reach media 18, visione 3,7 s. Lo slot delle 08:00 e' stato il migliore in 4 giorni su 5 (007, 010, 013), ma e' sempre anche il primo del giorno: non separabile dal tema.
- Buffer non da' visite al profilo ne' nuovi follower: non stimati.
### Virali (virali.md 12/12)
Gancio che apre con un conto o un errore, mai una promessa; lista o tabella che si riempie a schermo; obiettivo grande tagliato in importi piccoli (tryvolume.app, creatorhouse.app: dati di vendor su piccoli campioni).
### Decisione e variabile testata
- 013 supera di oltre 1,5 volte l'ER mediano (0%): SERIE VINCENTE. 018 = variante (a) di 013: stesso formato, stesso tema (affitto + detrazione nel 730), pubblico nuovo (universitari fuori sede).
- Variabile del giorno (una sola, formato fisso): l'ARGOMENTO. 016 = bonus con scadenza tra 19 giorni (urgenza vera), 017 = rimborso automatico per legge (bollette), 018 = controllo vicino al vincitore.
- Risultato atteso: 018 con reach e visione vicine a 013 (oltre 100 e oltre 5 s) se il tema affitto/730 e' cio' che ha funzionato; 016 sopra 015 sulla visione se l'urgenza della scadenza trattiene.
- Scartati: canone Rai senza TV (90 €, scadenza 31/1/2027, ottimo per un prossimo giorno, ma stesso importo di 017); bonus Natale 100 € (non esiste nel 2026: misura solo 2024, studiopiro.it, stranieriditalia.com); servizio civile (bando chiuso il 6/11).
### Ganci 2 e 3 (5 alternative, voto 0-12 sui criteri di LEARNING.md)
- 016: [rilancio] "60 € al mese, fino a 720 €, solo se la chiedi" 11 (g2) | [scadenza] "Scadenza: 31 dicembre" 11 (g3) | [trabocchetto] "In busta paga non arriva nulla" 9 | [numero] "Esente da tasse" 7 | [domanda] "Hai due figli?" 6.
- 017: [rilancio] "Luce e gas: 30 giorni, se tarda fino a 90 €" 10 (g2) | [trabocchetto] "E il bello? Non devi chiederli" 11 (g3) | [errore] "Reclamo al telefono? Non conta" 8 (scartato: il TIQV ammette anche moduli web; non verificato) | [numero] "Trenta, sessanta, novanta" 8 | [domanda] "Ti hanno risposto?" 6.
- 018: [rilancio] "19% dell'affitto, fino a 500 € l'anno" 11 (g2) | [trabocchetto] "Niente redditi? Lo scaricano i tuoi" 10 (g3) | [condizione] "100 km da casa? Ti spetta" 9 | [numero] "Codice 18 nel 730" 7 | [domanda] "Paghi in contanti?" 7.
### Fonti verificate oggi (lette)
- Bonus mamme 2026: scheda INPS (60 € mensili per max 12 mensilita') + cecchinatohr.it e centrofiscale.com (720 €, 2 figli col piu' piccolo sotto i 10 o 3+ sotto i 18, redditi da lavoro fino a 40.000 €, non imponibile e fuori ISEE, domanda entro 31/12/2026, 31/1/2027 se requisiti maturati a dicembre; esclusi mesi a tempo indeterminato con 3+ figli e lavoratrici domestiche).
- ARERA: TIQV allegato A delibera 399/2025/R/com "In vigore dal 1 gennaio 2026": art. 15.1 risposta motivata ai reclami scritti 30 giorni solari; art. 19.1 indennizzo automatico base 30 €; art. 19.2 doppio oltre il doppio dello standard, triplo oltre il triplo; art. 20 esclusioni (forza maggiore, cliente o terzi); art. 21.1 detrazione nella prima bolletta utile. Conferme: quifinanza.it, brocardi.it (gennaio 2026).
- Studenti fuori sede: money.it (19% su max 2.633 €, 100 km, contratti ammessi, genitore se a carico, UE, telematiche escluse, righi E8-E10 cod. 18), orizzontescuola.it e quifinanza.it (500,27 €, provincia diversa, pagamento tracciabile). Non usata l'eccezione dei 50 km (solo money.it).
### Controllo qualita'
- Durate 35,3 / 34,7 / 34,2 s; 1080x1920 con audio; picco -1,4 / -1,4 / -1,3 dBFS; voce Nicola a 1.2 (fast.py, LEARNING 11/12; il prompt della pianificata dice ancora 1.05: segnalato a Marco), musica in ducking; durata scena = durata voce, nessuna parola tagliata.
- Tempi: gancio 2 a 4,3 / 3,9 / 3,7 s; gancio 3 a 8,3 / 7,9 / 8,1 s; SEGUIMI a 10,9 / 10,4 / 10,8 s; SALVA a 28,0 / 27,8 / 26,5 s; poi SEGUIMI ogni giorno un nuovo metodo e chiusa ad anello.
- Corretto prima del render: 017 era 38,3 s e il seguimi cadeva a 9,6 s -> parlato accorciato e gancio 3 allungato; 018 da 37,2 a 34,2 s; parola isolata "O" nella scena 7 di 016 unita a "O PATRONATO"; bolletta ingrandita, tocco di laurea con bordo bianco (spariva sullo sfondo), scritta DICEMBRE ridotta.
- Nuovi disegni in fast.py: calendar, bill, mail, cap. Copertine (tools/thumb.py webora-016/017/018) controllate a piena grandezza e a 270 px; spostate monete e chip che si sovrapponevano al calendario (016) e ai libri (018).
- Punteggi: 016 87, 017 84, 018 85. Onesta': importi dalle fonti, "fino a" e condizioni nella scena 2 e nei passi, limite in una frase.
- Buffer: 016 -> 6b1ccf8af30f22d706a7522e (08:00), 017 -> 6b1ccf8b669944ad5fb3b09b (13:00), 018 -> 6b1ccf8b6424bceeb2f90e8b (19:00); source -cop.mp4, thumbnailOffset 100 e isAiGenerated true verificati nella risposta. Primo commento da incollare a mano (piano gratuito).

## 13/12/2026 - video 019-021 (terzo giorno MONEY MAKER, fast.py)
### Dati (Buffer, aggiornati 12/12 20:19 UTC; i video del 12/12 hanno 8-13 ore)
- 013 AFFITTO UNDER 31: reach 119, 3 like, 5,87 s (resta il migliore). 015 BONUS NUOVI NATI: reach 109, 4,33 s (cresciuto da 56). 016 BONUS MAMME (08:00 del 12/12): reach 109, 1 like, 4,55 s. 014 LIBRETTO: reach 44, 4,94 s. 017 RECLAMO BOLLETTA: reach 25, 3,26 s (il piu' debole dei money maker). 018 FUORI SEDE: reach 17, 5,63 s (19:00, meno di 3 ore di dati alla lettura).
- Confronto (n=6 contro 3, solo ipotesi): money maker reach media 70, visione 4,8 s; ultimi 3 vecchi (010-012) reach 19, visione 3,6 s. Bonus e detrazioni personali (013, 015, 016) oltre 100 di reach; reclamo bollette (017) sotto 30.
- 0 commenti, 0 salvataggi, 0 condivisioni su tutti i 18 video. Buffer non da' visite al profilo ne' nuovi follower: non stimati.
### Virali (virali.md 13/12)
Video corto che si ripete mentre si legge la lista in didascalia; CTA "salvalo" esplicita; testo grande per chi guarda senza audio (tryvolume.app, retiplex.com, viralfinder.ai: blog di vendor, solo schemi).
### Decisione e variabile testata
- Variabile del giorno (una sola, formato fisso): DURATA piu' corta, 32-33,5 s con 11 scene (prima 34-35 s con 12). Motivo: visione media 4-6 s, completamento 13-17%; un video piu' corto alza la percentuale vista a parita' di secondi.
- Risultato atteso: completamento sopra il 17% (013) su almeno due dei tre, visione media non sotto 4,5 s.
- Filoni: 019 bonus con scadenza (come 016, il tipo che distribuisce), 020 detrazione (come 013), 021 guadagno con un'abilita' (micro-servizi). Lo slot 08:00 va al bonus nido (scadenza vera tra 18 giorni).
- Scartati: indennizzo AGCOM per reclamo telefonia senza risposta (2,50 €/giorno fino a 300 €: stesso angolo di 017, che e' il piu' debole); bollo sul conto corrente 34,20 € (trucco complicato, rischio di consigli sbagliati); trattamento integrativo 1.200 € (condizioni 2026 non verificate oggi); canone Rai 90 € (importo gia' usato).
### Ganci 2 e 3 (5 alternative, voto 0-12 sui criteri di LEARNING.md)
- 019: [rilancio] "Fino a 3.600 € l'anno, ISEE fino a 25.000" 11 (g2) | [scadenza] "Ma scade il 31 dicembre" 11 (g3) | [trabocchetto] "Non e' automatico: va chiesto" 9 | [numero] "Undici rette rimborsate" 7 | [domanda] "Paghi la retta del nido?" 7.
- 020: [rilancio] "19% del veterinario, fino a 80 €" 10 (g2) | [trabocchetto] "I primi 129 € non contano" 11 (g3) | [errore] "Paghi in contanti? Li perdi" 10 | [condizione] "Il cane deve avere il microchip" 8 | [domanda] "Quanto spendi dal veterinario?" 6.
- 021: [rilancio] "Fino a 15.000 € l'anno senza tasse sul reddito" 11 (g2) | [trabocchetto] "Ma non vale ovunque" 10 (g3) | [numero] "Sotto 5.000 € niente contributi" 9 | [mito] "Serve la partita IVA? No" 7 (scartato: dipende dal tipo di rapporto) | [domanda] "Fai l'arbitro la domenica?" 7.
### Fonti verificate oggi (lette)
- Bonus asilo nido: notizia INPS 31/03/2026 (testo letto solo in sintesi: la pagina restituiva il menu), investireoggi.it 02/04/2026 ("fino a 3.600 euro annui", scadenza "31 dicembre di questo stesso anno", una sola domanda fino ad agosto dell'anno dei 3 anni, ricevute entro il 30 aprile dell'anno dopo, Assegno Unico neutralizzato), partitaiva.it (3.600 con ISEE fino a 25.000, 2.500 fino a 40.000, 1.500 oltre o senza ISEE; 11 mensilita').
- Spese veterinarie: quifinanza.it (19%, franchigia 129,11, tetto 550 € per contribuente, max 79,97 €, codice 29, esclusi alimenti e accessori, pagamento tracciabile salvo farmaci), money.it (righi E8-E10, riduzione oltre 120.000 € di reddito), brocardi.it 10/10/2026 (microchip e anagrafe obbligatori per i cani). Nessuna fonte descrive cambi per le spese 2026: detto "nel 730" senza anno.
- Lavoro sportivo: quifinanza.it 23/09/2026 (art. 36 c.6 D.Lgs. 36/2021: 15.000 € esenti IRPEF per anno solare; art. 25 ruoli; ente iscritto al RASD; autodichiarazione; cita circolare AdE 7/E del 7/8/2026), fiscoetasse.com (co.co.co. fino a 5.000 € senza contributi, riduzione 50% fino al 31/12/2027), businessonline.it (esenzione per anno solare). Non usato il limite di 85.000 € (fonti in disaccordo).
### Controllo qualita'
- Durate 32,2 / 32,5 / 33,5 s; 1080x1920 con audio; picco -1,4 / -1,3 / -1,5 dBFS; voce Nicola a 1.2 (fast.py, LEARNING 11/12; il prompt della pianificata dice 1.05: segnalato di nuovo a Marco); musica in ducking; durata scena = durata voce, nessuna parola tagliata.
- Tempi: gancio 2 a 4,0 / 2,6 / 3,2 s; gancio 3 a 7,8 / 7,8 / 7,7 s; SEGUIMI a 10,7 / 10,8 / 10,0 s; SALVA a 24,9 / 26,1 / 26,7 s; poi SEGUIMI ogni giorno un nuovo metodo e chiusa ad anello.
- Corretto prima del render: 021 g2 troppo lungo (5,9 s, seguimi a 11,4) -> parlato accorciato; scene dei passi accorciate per stare sotto 34 s; "microchip" scritto "microcip" nel parlato; 020 la pillola verde "PROSSIMA VISITA" usciva dallo schermo -> divisa in due gruppi e rigenerato; 021 tolto il cordino del fischietto che toccava il pallone.
- Nuovi disegni in fast.py: blocks (cubi A-B-C), dog (musetto con croce verde), whistle (pallone che rimbalza + fischietto). Copertine webora-019/020/021 controllate a piena grandezza e a 270 px; spostati scontrino e monete che toccavano cane e cubi, chip SENZA TASSE staccato dal pallone.
- Punteggi: 019 86, 020 82, 021 83. Onesta': importi dalle fonti, "fino a" e condizioni nella scena 2 e nei passi, limite in una frase; 021 dice che il compenso lo decide la societa' (in didascalia).
- Buffer: 019 -> 6b1e1fffcc218f1d97832dca (08:00), 020 -> 6b1e200a74fb1334092faf38 (13:00), 021 -> 6b1e200abee0e9daaebc3ded (19:00); source -cop.mp4, thumbnailOffset 100 e isAiGenerated true verificati nella risposta. Primo commento da incollare a mano (piano gratuito).

## 16/12/2026 - video 022-024 (quarto giorno MONEY MAKER, fast.py)
Nota: il 14 e il 15/12 non risulta nessun post ne' su Buffer ne' nel repo.
### Dati (Buffer, 15/12 19:22 UTC)
- 013: reach 120, 3 like, 6,35 s. 021 SPORT: reach 119, 1 like, 1 condivisione (la prima), 6,37 s. 019 NIDO: reach 112, 2,98 s (il piu' basso dei money maker). 015: 110, 4,5 s. 016: 109, 4,67 s. 018: 100, 3,96 s. 017: 48, 3,9 s. 014: 44, 5,25 s. 020 VETERINARIO: 11, 6,43 s.
- Money maker (n=9): reach media 86, visione 4,9 s; ultimi 3 vecchi (010-012): 19 e 3,6 s. Commenti e salvataggi ancora 0. Buffer non da' visite al profilo ne' nuovi follower: non stimati.
### Decisione e variabile testata
- VOCE a 1.05 (013-021 erano a 1.2). Il prompt della pianificata impone 1.05 ("non alzarla mai", prevale su tutto); LEARNING.md 11/12 dice 1.2. Impostata nel campo "speed" dello spec, default del motore invariato: serve che Marco scelga un solo valore.
- Risultato atteso: visione media sopra 4,9 s su almeno due dei tre.
- Filoni: 022 detrazione (risparmio), 023 rimborso per legge legato ai voli di Natale, 024 guadagno con una passione (come 021).
- Scartati: canone Rai 90 € (importo gia' usato), interessi mutuo 760 € (troppo noto), detrazione sport ragazzi 40 € (importo debole), funghi nel 024 (regole di vendita non verificate: solo tartufi).
### Ganci 2 e 3 (5 alternative, voto 0-12)
- 022: [rilancio] "Fino a 190 € l'anno per ogni figlio" 10 (g2) | [errore] "C'e' un errore che te li fa perdere" 11 (g3) | [numero] "Tre figli, 570 €" 9 | [trabocchetto] "I libri non contano" 8 | [domanda] "Paghi la mensa?" 7.
- 023: [rilancio] "Fino a 600 € a testa, per legge europea" 11 (g2) | [trabocchetto] "Partire in ritardo non basta" 11 (g3) | [numero] "250, 400 o 600: decide la distanza" 9 | [domanda] "Voli a Natale?" 7 | [mito] "Sciopero? Non sempre vale" 8.
- 024: [rilancio] "Fino a 7.000 € l'anno, 100 € di tasse" 11 (g2) | [divieto] "Senza un documento e' vietato" 11 (g3) | [numero] "Esame: 25 domande" 7 | [domanda] "Hai un cane?" 8 | [trabocchetto] "Di notte e' vietato" 8.
### Fonti verificate oggi (lette)
- Scuola: quifinanza.it, caafemiliaromagna.it (19%, max 190 € per figlio, tracciabile), orizzontescuola.it (ammesse/escluse), investireoggi.it (limite 1.000 € dal 1/1/2025, L. 207/2024, senza scadenza: vale anche per le spese 2026, inferenza). Mensa in contanti: ammessa con attestazione (quifinanza), detto in didascalia.
- Voli: Your Europe (3 ore all'arrivo, 250/400/600, circostanze eccezionali, ambito), adnkronos 7/7/2026 e aecifirenze.it: la riforma (Reg. UE 2026/2202, in vigore da ottobre 2026, applicazione attesa nell'autunno 2027) lascia invariati importi e soglia. Testo del nuovo regolamento non letto: data di applicazione non confermata su EUR-Lex.
- Tartufi: Risoluzione AdE 10/E del 13/2/2019 (7.000 €, 100 €, 16 febbraio, titolo regionale), fiscoetasse.com 22/1/2026 (in vigore nel 2026), quifinanza.it, regione.lazio.it (tesserino, esame), L. 752/1985 art. 5, 6, 18 (esame, cane addestrato, calendario, sanzioni).
### Controllo qualita'
- Durate 34,2 / 33,8 / 34,6 s; 1080x1920, 30 fps, audio; picco -1,4 dBFS su tutti; musica in ducking; durata scena = durata voce.
- Tempi: gancio 2 a 2,9 / 3,4 / 3,0 s; gancio 3 a 6,9 / 6,3 / 7,1 s; SEGUIMI a 10,1 / 10,3 / 10,2 s; SALVA a 26,8 / 26,8 / 27,4 s.
- NOVITA': voce controllata con trascrizione automatica (sherpa-onnx whisper-small) e confrontata col copione. Corretto 022: "Somma mensa, gite" e "zaino" si capivano male -> frasi riscritte. "zaino" e' una parola a rischio per Nicola: evitarla nel parlato.
- Corretto: seguimi a 8,9-9,6 s -> ganci 3 allungati; titolo notifica tagliato in 023; croce del veterinario tolta dal cane in 024; copertina 022 (19% coperto dallo zaino) e 024 (terra marrone -> viola).
- Punteggi: 022 86, 023 87, 024 85. Onesta': importi dalle fonti, "fino a" e condizioni nella scena 2 e nei passi, limite in una frase; 024 dice che trovarli non e' garantito e in didascalia che 7.000 € e' un tetto di vendite.
- Buffer: 022 -> 6b22176d5737ad864467d934 (08:00), 023 -> 6b22176d3bd148c2c9ab559a (13:00), 024 -> 6b22176e3bd148c2c9ab559b (19:00); thumbnailOffset 100 e isAiGenerated true verificati.
- NOVITA' BUFFER: create_post non accetta piu' l'URL del video. Prima upload_asset con l'URL raw (SHA) del -cop.mp4, poi assets[0].video.id. La risposta mostra un source interno di Buffer, non il nome del file: per controllare la copertina confrontare la dimensione in byte restituita da upload_asset con quella del -cop.mp4.

## 17/12/2026 - video 025-027 (quinto giorno MONEY MAKER, fast.py)
### Dati (Buffer, 16/12 19:25 UTC)
- 022 SCUOLA (12 h): reach 12, 4,57 s. 023 VOLO (7 h): reach 16, 3,95 s. 024 TARTUFI (meno di 2 h): 0. Troppo presto.
- Money maker con piu' di 24 h (013-021, n=9): reach media 86, visione media 5,1 s. Migliori: 013 (120, 6,27 s, 3 like) e 021 (119, 6,43 s, 1 condivisione). Ultimi 3 vecchi (010-012): reach media 19, visione 3,6 s.
- Commenti e salvataggi 0 su tutti. Buffer non da' visite al profilo ne' nuovi follower: non stimati.
### Decisione e variabile testata
- Variabile: ampiezza del pubblico (filone). Temi quasi per tutti (lavoretti, cinema, spesa) al posto di condizioni strette. Voce 1.05, formato e durata uguali a ieri.
- Risultato atteso: reach oltre 100 su almeno due dei tre a 48 h, visione sopra 5 s.
- Scartati: penale sul trasferimento del conto (40 euro, meccanismo poco chiaro), Resto al Sud 2.0 (40.000 euro: voucher per imprese, "facili" sarebbe ingannevole), soglia 2.000 euro vendite online (importo gia' usato).
### Ganci 2 e 3 (5 alternative, voto 0-12)
- 025: [rilancio] "Fino a 1.100 di tasse gia' trattenute" 11 (g2) | [scadenza] "Non tornano piu', e c'e' una scadenza" 11 (g3) | [numero] "Il 20% di ogni ricevuta" 9 | [domanda] "Hai fatto la dichiarazione?" 7 | [mito] "Pensi di averle perse?" 8.
- 026: [rilancio] "Fino a 94 lordi al giorno, senza esperienza" 11 (g2) | [trabocchetto] "Una richiesta svela la truffa" 12 (g3) | [numero] "Bastano due foto" 9 | [domanda] "Sei mai stato su un set?" 7 | [limite] "Solo quando ti chiamano" 6.
- 027: [rilancio] "Fino a 3.790 l'anno, in quattro" 10 (g2) | [errore] "Un errore la fa crollare a 420" 12 (g3) | [numero] "Quasi il 40% in meno" 9 | [domanda] "Guardi lo scaffale basso?" 6 (posizione non verificata) | [trabocchetto] "Dipende dalla citta'" 8.
### Fonti verificate oggi (lette)
- 025: art. 13 c. 5 TUIR su brocardi.it (1.265 euro di detrazione fino a 5.500 di reddito, redditi art. 67 c. 1 lett. l inclusi); money.it (ritenuta 20%, recupero solo con la dichiarazione, soglia 5.500); investireoggi.it 11/12/2026 (soglia 5.500, contributi INPS oltre 5.000); pmi.it e investireoggi.it (tardiva entro 1/2/2027, 25 euro se non emergono imposte). Conto: 23% di 5.500 = 1.265, imposta zero; 20% di 5.500 = 1.100. Pagine dell'Agenzia delle Entrate non lette. Fiscozen cita 4.800 (soglia di esonero dalla dichiarazione), tuttocalcolato 8.500 (scartato).
- 026: castingeprovini.com (94 euro lordi "secondo regolare CCNL generici dello spettacolo"), ticonsiglio.com (94 generici, 150 speciali), imoviez.it (94 + 30 prova costumi), money.it (86-100 lordi, 8-10 ore), fanpage.it (truffa con richieste di denaro). Gli annunci letti sono scaduti. La tabella su ilccnl.it (2023) da' una paga base piu' bassa: non e' chiaro il raccordo, quindi nel video non si dice "minimo di legge".
- 027: puntovendita.info, tg24.sky.it 2/9/2026, fanpage.it (tutte dallo stesso comunicato Altroconsumo; dossier originale non letto). Rilevazione 16/2-13/3/2026, 1.158 negozi, 67 citta'.
### Controllo qualita'
- Durate 35,5 / 34,6 / 35,1 s; 1080x1920, 30 fps, audio; picco -1,4 / -1,4 / -1,5 dBFS; voce 1.05; musica in ducking; trascrizione automatica confrontata col copione.
- Tempi: gancio 2 a 3,4 / 3,7 / 3,4 s; gancio 3 a 6,9 / 7,9 / 6,7 s; SEGUIMI a 10,1 / 10,6 / 10,6 s; SALVA a 28,4 / 26,9 / 27,0 s.
- Corretto: 025 da 36,7 a 35,5 s; seguimi sotto i 10 s in 025 e 027 (ganci 3 allungati); ricevuta, ciak e carrello alzati perche' toccavano le parole; 026 "Ciak, si gira" e "paga te" riscritti; copertina 026 (etichetta tagliata, importo troppo in alto).
- Punteggi: 025 85, 026 88, 027 87. Onesta': importi dalle fonti, "fino a" e condizioni nella scena 2, limite in una frase e piu' esteso in didascalia.
- Voce: la pianificata dice 1.05, LEARNING.md (11/12) dice 1.2: usata 1.05.
- Buffer: 025 -> 6b236a2d9e2b71323a165167, 026 -> 6b236a2d7f34d5a51fd73781, 027 -> 6b236a2d7f34d5a51fd73782 (08:00, 13:00, 19:00); byte dell'asset uguali al -cop.mp4, thumbnailOffset 100 e isAiGenerated true verificati. Nota: subito dopo il push il link raw puo' dare 404 per 1-2 minuti.
