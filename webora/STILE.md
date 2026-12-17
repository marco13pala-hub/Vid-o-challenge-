# STILE WEBORA (direttiva O di Marco, 09/12/2026)
- VINCOLO DI MARCO (09/12 ore 03:36, sostituisce la liberta' della direttiva O solo sul colore): il colore di brand WEBORA e' il VIOLA/INDIGO del logo (gradiente da #7b6cff a #4430e6, bianco, lavanda #d6d0ff, inchiostro #1f1580). Tutti i video WEBORA usano questa palette. Logo ufficiale: webora/logo-brand.jpg (da usare cosi' com'e', mai ridisegnato).
- Tutto il resto (personaggi, tipografia, layout, motore) resta libero.
- Nuovo motore: tools/motore2.html + tools/motore2.py (canvas, tipografia cinetica, Anton + Poppins). Scene di esempio: webA, webB (WEBORA), ldaA, ldaB (Libera di Amare). Uso: python3 tools/motore2.py <scena> <durata> <audio.m4a> <out.mp4> <W> <H>. L'audio si ricava dal motore vecchio (voce + musica) con lo stesso timing.
- REGOLA ANTI-SOVRAPPOSIZIONE (Marco): nessun testo o elemento deve coprirne un altro. Controllare con un contact sheet di almeno 10 fotogrammi per video, includendo gli istanti di transizione e tenendo conto dello zoom di camera.

## 09/12 mattina (agente WEBORA, video 007-009): motore webora/make.py + engine.html evoluto
- Palette di brand applicata al motore dei reel: inchiostro #1f1580 al posto del nero, viola #4430e6/#7b6cff al posto del blu, gradiente del logo su sfondo "v"; nuovi sfondi "k" (notte viola scuro), "l" (lavanda #d6d0ff), "r" (rosso allarme, solo per le scene di errore/pericolo). Logo ufficiale (logo-brand.jpg) nella pillola WEBORA in basso a sinistra.
- Aree sicure Instagram: testo spostato piu' in basso (top 112 px) e piu' stretto (600 px), oggetti contenuti tra il testo e y=1020 (930 se c'e' l'adesivo), adesivo della parola chiave spostato da basso-destra (sotto i pulsanti di Instagram) a sinistra a y=960, piu' grande.
- Nuove prop narrative (M5-M7): "sms" (schermata di blocco con notifiche che arrivano), "code" (6 caselle che si riempiono cifra per cifra, stato pericolo o PIN protetto), "quiz" (A/B con conto alla rovescia 3-2-1 e rivelazione), "devices" (computer vs telefono con lente che salta sul telefono), "review" (recensione a stelle con risposta del titolare che si scrive da sola), "clock" (orologio con lancette che girano e ora in evidenza). Campo scena "tsize" per la dimensione del testo e "midcta_text" per il testo dell'adesivo.
- Sound design: suoni dedicati alle nuove prop (doppio bip notifica, tick per ogni cifra, conto alla rovescia + din alla rivelazione, whoosh della lente, ticchettio dell'orologio). Musica: 4 atmosfere ("mood": bright, tense, warm, drive) con accordi, tempo e batteria diversi + pad; ducking automatico: la base scende quando parla Nicola.
- Perche': Marco vedeva video piatti e tutti uguali; ora ogni video ha primo fotogramma, sfondo dominante, oggetto e musica diversi. Motore2 (tools/motore2.*) resta come motore sperimentale a scene scritte a mano: non usato per i reel quotidiani perche' non legge gli spec.

## 10/12 (video 010-012)
- tools/thumb.py: helper comuni WEBORA (w_logo pillola col logo ufficiale, w_chip etichetta con bordo inchiostro, w_confetti, w_phone, w_taps cerchi di tocco colorabili) + copertine webora-010/011/012. Riutilizzarli per le prossime copertine.
- Struttura dei reel: tre ganci (0-2, 7-8, 11-12 s) e scena risorsa a 15-16 s (regola fissa di Marco del 10/12). Nessuna modifica a make.py/engine.html oggi.
- Attenzione: la prop "free" accetta solo parole brevi nel cerchio (max ~4 caratteri); per parole lunghe usare "big" con fs 72.

## 10/12 tardi: motore veloce webora/fast.py (Marco: "piu' veloce e dinamico, vedi automation Lumi")
- Adattato dal modello Lumi approvato (lumi/fast.py): 1080x1920, parole giganti a tempo con la voce (Anton, "*" = gialla gigante; con "cta": true pillola verde), colpo di zoom e scossa a ogni parola, stacchi con scorrimento + flash + sdoppiamento RGB, cassa a 128 bpm con whoosh e colpi, barra di avanzamento gialla, pillola logo.
- Voce Nicola (tools/tts.py) a 1.2; la durata di ogni scena = durata della voce (niente "ATTENZIONE voce").
- Disegni: plane, coins, piggy, phone, box, receipt, clock, check, warn, comment (sito + barra che scrive ANTEPRIMA + GRATIS), follow (logo + "+ SEGUI"), save (segnalibro). Aggiungere nuovi art_<nome> nello stesso stile.
- Modello: specs/000-modello-veloce-volo.json -> videos/000-modello-veloce-volo.mp4 (31,5 s; ganci a 0 / 5,0 / 7,9 s, ANTEPRIMA a 10,4 s, SALVA 24,9 s, SEGUI 26,6 s).
- Aggiornato: CTA del mezzo = scena art "follow" (SEGUIMI per risparmiare o fare soldi); chiusura = "save" + "Seguimi: ogni giorno un nuovo metodo". La scena "comment" con ANTEPRIMA resta nel motore ma non si usa.

## 11/12 (video 013-015, money maker)
- fast.py: nuovi disegni art_house (casa con chiave e targhetta AFFITTO) e art_stroller (carrozzina che dondola con cuore); art "phone" accetta "msg": [titolo, testo] dallo spec; parole "*" con "cta": true limitate a 800 px (prima "RISPARMIARE" usciva dallo schermo).
- tools/thumb.py: helper w_hook(importo, FACILI?) + copertine webora-013 (casa e chiave, indigo notte), webora-014 (buoni Libretto Famiglia, lavanda), webora-015 (carrozzina + calendario, viola).

## 12/12 (video 016-018, money maker)
- fast.py: nuovi disegni art_calendar (calendario con il giorno cerchiato in rosso che si disegna; default 31 DICEMBRE), art_bill (bolletta luce e gas con lampadina, fiamma e timbro RECLAMO), art_mail (busta che vola con etichetta DATA), art_cap (tocco di laurea con nappa su libro, bordo bianco per staccarsi dallo sfondo scuro).
- tools/thumb.py: helper w_coin + copertine webora-016 (calendario 31 + pila di monete, indigo notte), webora-017 (bolletta con timbro RECLAMO + monete, viola acceso), webora-018 (tocco di laurea su libri + casetta AFFITTO, indigo notte con alone verde).

## 13/12 (video 019-021, money maker)
- fast.py: nuovi disegni art_blocks (cubi A-B-C che cadono e si impilano), art_dog (musetto di cane con orecchie che oscillano + croce verde del veterinario), art_whistle (pallone che rimbalza + fischietto con onde sonore).
- tools/thumb.py: helper w_block + copertine webora-019 (torre di cubi + monete, viola caldo con alone rosa), webora-020 (musetto di cane + scontrino 19%, indigo notte con alone ambra), webora-021 (pallone + fischietto, indigo con alone azzurro).
- Pillola verde: max ~12 lettere per gruppo ("PROSSIMA VISITA" usciva dallo schermo nel colpo di zoom).

## 16/12 (video 022-024, money maker)
- fast.py: nuovi disegni art_backpack (zaino con scontrino che esce), art_card (carta con spunta verde), art_truffle (tartufo che spunta dal bosco). Campi nuovi dello spec: "speed" (velocita' voce per tutto il video, default 1.2), "day"/"month" per art calendar, "cross": false per art dog (senza croce del veterinario).
- tools/thumb.py: copertine webora-022 (zaino + scontrino 19%, viola acceso), webora-023 (aereo + tabellone RITARDO +3h, notte), webora-024 (tartufo + bosco, terra viola scuro). Logo a y 1550 per restare dentro la zona 240-1680.
- Titolo della notifica in art phone: massimo ~18 lettere ("Reclamo alla compagnia" usciva dal riquadro).

## 17/12 (video 025-027, money maker)
- fast.py: nuovi disegni art_slip (ricevuta con la fetta -20% che si stacca), art_clap (ciak che batte), art_photos (foto VISO e INTERA), art_cart (carrello che corre e si riempie), art_shelf (scaffale con cartellini rossi e verdi).
- tools/thumb.py: copertine webora-025 (ricevuta + monete), webora-026 (ciak + riflettori), webora-027 (carrello). Nelle etichette bianche evitare lettere come g e p: il bordo le taglia in basso.
