# REGOLE IN VIGORE DAL 22/12/2026 (WEBORA 3.0): prevalgono su tutto il testo più sotto
- INVII FERMI per i contatti a freddo: manca una base giuridica verificata (art. 130 Codice privacy, un indirizzo pubblicato online non è un consenso). Nessuna prima email e nessun follow-up finché `puo_partire()` in `_sistema/email_gen.py` (repo PREVIEW-E-SITI-) dà un motivo di blocco. Il blocco lo toglie solo Marco.
- Testi: solo le quattro varianti A/B/C/D generate da `_sistema/email_gen.py`. Mai prezzi.
- Anteprime: solo con `_sistema/pubblica.py`. Link utilizzabile solo con `demo_verificata: true`.
- Contatti, invii, esclusioni e storico si scrivono SOLO nel pannello privato EMAIL WEBORA. Questo repo è pubblico: i registri CSV sono stati tolti il 22/12/2026 e non vanno ricreati qui. La copia è nel pannello (meta/archivio_log e meta/archivio_optout).
Le regole sotto sono lo storico, da leggere solo per tornare indietro.

# Outreach WEBORA via email (bozza, da attivare quando Gmail e' collegato)
Obiettivo: 20 email personalizzate al giorno a piccole attivita' italiane senza sito o con sito obsoleto, con UN solo scopo: far rispondere "anteprima". Il primo messaggio parla SOLO dell'anteprima e del motivo per cui conviene dire di si': niente prezzi (ne' 290 euro, ne' pacchetti, ne' canone), ne' nel primo messaggio ne' nel follow-up. Il prezzo si dice solo dopo, in conversazione, se l'anteprima piace. Mittente: weborastore.team@gmail.com (Marco, WEBORA).
Perche' email e non WhatsApp: il profilo WhatsApp di Marco e' stato bloccato a ottobre 2026; i messaggi automatici a freddo su WhatsApp rischiano un nuovo blocco. WhatsApp resta il canale della conversazione DOPO la risposta.

## Chi contattare
- Un solo settore al giorno, a rotazione ogni 4 giorni come per i prospect (centri estetici e parrucchieri, agenzie immobiliari, ristoranti e trattorie, B&B e case vacanza).
- Solo attivita' con un indirizzo email PUBBLICO e professionale (scheda directory, sito, pagina contatti). Mai email personali, mai indirizzi indovinati o dedotti, mai liste comprate.
- Solo se il sito manca o e' davvero obsoleto (non responsive, senza HTTPS, copyright vecchio, non funziona). Il fatto va VERIFICATO aprendo la pagina: se non e' verificato, l'osservazione non si scrive.
- Escludi catene e franchising, e chi e' in webora/outreach-log.csv (gia' contattato) o in webora/outreach-optout.csv (ha chiesto di non essere contattato). Meglio ditte e societa' che persone fisiche/ditte individuali con email personale.

## Regole di invio (non derogabili)
1. Massimo 20 email al giorno, una per azienda, tra le 9:00 e le 18:00 (Europe/Rome), mai nel weekend. Riscaldamento graduale del mittente: vedi la sezione ANTISPAM (parte da 5 al giorno).
2. Ogni email e' diversa e usa almeno UN fatto vero e verificato sull'attivita' (citta', cosa manca o cosa non va nel sito). Mai inventare clienti, recensioni, statistiche, premi, risultati garantiti.
3. Dice chi sei e perche' scrivi: nome, WEBORA, dove ha trovato l'attivita'. Nel piede: solo "Palazzo Consulting - P.IVA 15001770963" (formato deciso da Marco il 07/12/2026: niente riga di rinuncia, niente indirizzo, niente codice fiscale).
4. Se rispondono STOP/disiscrivimi/non scrivere piu': aggiungi l'indirizzo a outreach-optout.csv subito e non scrivere mai piu'. Se rispondono con interesse: non rispondere in automatico, avvisa Marco con un riepilogo (attivita', risposta, link).
5. Un solo follow-up, dopo 4 giorni lavorativi, solo se nessuna risposta e nessun STOP; poi basta.
6. Invio automatico diretto: dal 07/12/2026 Marco ha dato l'ok esplicito; l'agente invia direttamente le bozze di primo contatto nel rispetto di quota e antispam. Le anteprime ai clienti partono solo dopo l'etichetta "WEBORA Anteprima OK".
7. Il primo messaggio e' solo testo: nessun allegato, nessun link, nessun numero di telefono, nessun prezzo. L'email si chiude con la domanda "Vi va di vederla?"/"Ti va di vederla?" (niente frase "rispondi anteprima"). WhatsApp compare solo dopo la risposta, deciso da Marco.

## Struttura dell'email (60-90 parole, un solo invito, si ferma alla domanda)
Oggetto (corto, naturale, minuscolo ok, senza punti esclamativi, senza "gratis", senza maiuscole urlate, senza finti "Re:"/"Fwd:"; varia e testa): "{attivita'}, una domanda sul sito" / "{attivita'}: anteprima del sito" / "il sito di {attivita'}".
Corpo, in quest'ordine: 1) saluto + chi sono in una riga + dove ho trovato l'attivita' + osservazione vera e verificata; 2) cosa propongo: un'anteprima del loro sito, fatta con il loro nome e i loro dati; 3) IL MOTIVO PER DIRE DI SI' (2-3 motivi veri, in poche parole): la vedono prima di decidere qualsiasi cosa, senza impegno e senza costi; arriva in 24-48 ore su WhatsApp; e' fatta su misura per la loro attivita', non e' un modello generico; si guarda dal telefono, che e' da dove i clienti cercano; 4) chiusura: l'email si ferma con la domanda: Ti va di vederla? 5) firma "Marco" + "WEBORA", riga vuota, "Palazzo Consulting - P.IVA 15001770963".
Tono: da persona, dai del tu, caldo e diretto, frasi corte, grammatica e punteggiatura complete; niente "gentile cliente", niente gergo da agenzia, niente emoji, nessuna promessa di risultati.
Esempio (da riscrivere ogni volta con fatti veri):
> Ciao, sono Marco e creo siti per attivita' locali. Ho trovato {Nome attivita'} a {citta'} su {fonte} e ho visto che {osservazione verificata}.
> Mi piacerebbe prepararti un'anteprima del tuo sito, con il tuo nome e i tuoi dati. La vedi prima di decidere qualsiasi cosa, senza impegno e senza costi, e ti arriva in 24-48 ore su WhatsApp. Non e' un modello generico: e' fatta per la tua attivita', e si guarda bene dal telefono, che e' da dove molti clienti cercano.
> Ti va di vederla?
> Marco
> WEBORA
>
> Palazzo Consulting - P.IVA 15001770963
Follow-up (un solo, dopo 4 giorni lavorativi, 2 righe, niente prezzi): "Ciao, ti riscrivo solo per sapere se ti va di vedere l'anteprima del sito di {Nome attivita'}. Altrimenti nessun problema, non ti disturbo piu'." Poi firma e piede come sopra.

## ANTISPAM: cosa deve rispettare ogni email e ogni invio
Contenuto
- Solo testo semplice (niente HTML, immagini, firme grafiche, pixel di tracciamento, accorciatori di link, allegati). Nel primo messaggio nessun link e nessun numero.
- Niente parole e abitudini da spam: "gratis"/"gratuito" in oggetto, "offerta", "occasione", "garantito", "urgente", "ultima possibilita'", "clicca qui", simboli di valuta, punti esclamativi ripetuti, maiuscole urlate, emoji, troppi segni di punteggiatura. Una sola volta "senza costi" nel corpo va bene.
- Ogni email e' scritta apposta per quell'attivita' (fatto verificato diverso); mai lo stesso testo identico a piu' destinatari, mai segnaposto non riempiti.
- Oggetto coerente con il contenuto, mai ingannevole.
Invio
- Mittente reale e coerente (weborastore.team@gmail.com, nome "Marco - WEBORA"), mai cambiare mittente o aggirare i limiti.
- Riscaldamento dell'indirizzo: giorni 1-3 massimo 5 email al giorno, poi +5 ogni 2-3 giorni fino a 20, senza fermarsi per i rimbalzi, solo se nessuno segnala spam. Se il mittente e' nuovo o inattivo, prima qualche giorno di uso normale della casella.
- Spazia gli invii: tra 9:00 e 18:00, almeno 8-15 minuti (a caso) tra una email e l'altra, mai a raffica, mai nel weekend.
- Un'email per attivita', mai due contatti dalla stessa azienda lo stesso giorno, nessun reinvio a chi ha gia' ricevuto il follow-up.
- Ci si ferma subito (e si avvisa Marco) solo se arriva una segnalazione di spam o se Gmail/Google avvisa di limiti. I rimbalzi NON fermano gli invii (decisione di Marco 08/12/2026): l'indirizzo inesistente va in outreach-optout.csv e si scrive a un'altra attivita'.
Destinatari
- Solo email pubbliche professionali lette sulla pagina dell'attivita' o su una directory; mai indirizzi indovinati o comprati. Controlla che l'indirizzo sia scritto bene (sintassi) e che il dominio esista; scarta "noreply", "postmaster" e simili.
Tecnica (da fare una volta, la fa Marco)
- Il mittente @gmail.com ha gia' SPF e firma DKIM di Google. Per un risultato ancora migliore conviene un indirizzo col dominio di WEBORA (per esempio marco@weborastore.it con Google Workspace) con SPF, DKIM e DMARC attivi: se vuoi, ti preparo i record DNS da inserire.
- Prima di partire invia 3-5 email di prova (a una casella Gmail, una Outlook, una Yahoo) e controlla che arrivino in posta in arrivo e non in spam; un test come mail-tester.com dovrebbe dare almeno 9 su 10.
- Chiedi ai primi destinatari che rispondono di non spostare la mail in spam: le risposte e le conversazioni migliorano la reputazione del mittente.

## Tracciamento e apprendimento
- webora/outreach-log.csv: data, azienda, settore, citta', email, oggetto, osservazione usata, stato (bozza/inviata), follow-up, esito (risposta, interessato, STOP, nessuna risposta), note. Solo dati reali.
- Ogni giorno l'agente aggiorna gli esiti dalla casella (risposte e rimbalzi), poi confronta tasso di risposta per oggetto, settore, lunghezza, tipo di osservazione e orario (stesse regole di LEARNING.md: pochi dati = ipotesi, una variabile alla volta) e mette le regole in webora/PLAYBOOK.md.
- Rimbalzi (email inesistente): optout + log, si continua con altre attivita'. Segnalazioni di spam o avvisi Google: ferma l'invio e avvisa Marco.

## Da fornire a Marco prima di partire
1. Collegare Gmail (account weborastore.team@gmail.com) dai connettori di claude.ai.
2. Dati del mittente per il piede dell'email (forniti da Marco il 07/12/2026): Palazzo Consulting (ditta individuale) - P.IVA 15001770963 - Via Claudio Varalli 27 int. 2, 20021 Bollate (MI). Il piede di ogni email, sotto la firma, e' solo: "Palazzo Consulting - P.IVA 15001770963". Mai indirizzo, mai codice fiscale.
3. Ok esplicito per passare da bozze a invio diretto.

## Se una fonte web non si apre (decisione Marco 08/12/2026)
Marco ha autorizzato la lettura di qualsiasi sito pubblico: non chiedere conferme. L'08/12 sette giri non hanno inviato perché caasa.it dava PROVENANCE_REQUIRED. Non fermarti su una fonte bloccata:
1. Cambia fonte: sito proprio dell'attività, altre directory (tuttocitta, paginegialle, hotfrog), Facebook pubblico, WebSearch "<nome> <città>".
2. Il fatto da citare deve essere sempre verificato su una pagina che hai letto in quel giro. Mai scriverlo solo dal registro.
3. Se un'attività non si riesce a verificare, passa alla successiva (anche di un altro settore). Prova almeno 8 attività prima di chiudere un giro senza invii.
4. Se la quota è indietro, recupera nei giri successivi (2-3 invii a giro, distanziati, tra le 9:00 e le 18:00).
