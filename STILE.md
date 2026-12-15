# STILE e motore (Libera di Amare) - direttiva O
Cosa e' cambiato nello stile e nel motore, e perche'. I video vecchi si rigenerano con tools/make_video.py (motore 1, invariato).

## 2026-12-15 - STILE VIGNETTE (tools/vignette.py)
Richiesto da Marco con un reel di riferimento. Regole, cast e spec in VIGNETTE.md.

## 2026-12-09 - MOTORE 3 (tools/motore3.py)
Perche': dal 07/12 i reel erano tutti uguali (stesso sfondo per guida, stessa ragazza, stesso primo fotogramma) e sono scesi a 85-137 views contro 850-2.100 di fine novembre (correlazione, non causa: nel frattempo e' cambiato anche il formato e c'e' stato un buco di pubblicazione 02-05/12). Marco li vede "piatti".
Cosa cambia:
- Palette libera per video (non piu' blu/rosso/arancio fissi): oggi notte verde-acqua (da Lui), notte prugna + rosa acceso (Amare), corallo luminoso + giallo (Andare).
- Personaggi diversi per video (capelli, taglio, carnagione, maglione), con occhi a pupilla che guardano (giu', telefono, camera), sopracciglia espressive, ciglia, lacrime (cry), vergogna (shy), decisione (firm). Primo piano "face" per i momenti emotivi.
- Scene-oggetto nuove con un'azione: schermata di blocco con ora e notifica, chat con "ultimo accesso" e occhio che controlla, contatto che si cancella e il numero che riappare da solo (momento memorabile), carte A/B con rivelazione, contatore che conta e tacche che si moltiplicano, parola gigante, chat con "sta scrivendo".
- Tipografia cinetica: *parole chiave* in colore accento, piu' grandi, con pop e micro-shake; va a capo invece di rimpicciolire; ombra per leggibilita'. Il gancio e' completo al fotogramma 0.
- Transizioni alternate (scorrimento, punch, flash) e camere diverse (push, pull, pan, punch).
- Audio: musica sintetizzata in due tempi (tensione minore con battito di cuore, poi luminosa in maggiore dalla scena "svolta"), effetti sonori sintetizzati (impatto iniziale, whoosh, pop, tick, ding, campanella sulla svolta), musica in sidechain sotto la voce.
- Aree sicure: pulsante LINK IN BIO spostato piu' in alto (y 1360) e a sinistra del bordo destro; testi chiave tra y 190 e 1560.
- A meta' video la scena "bio" mostra la COPERTINA della guida (non piu' un cuore) + LINK IN BIO.
Cosa osservare: tempo medio di visione (oggi ~4-6 s su 17-33 s), ER, salvataggi/condivisioni contro i reel motore 1.

## 2026-12-09 pomeriggio - VOCE
Provata Kokoro "if_sara" (skill universal-production-studio); Marco preferisce la voce di prima, Piper "paola", che resta la voce di Libera di Amare. Restano il mix pulito e la normalizzazione a -14 LUFS. I reel delle 15:00 e 20:00 sono stati rigenerati con Paola.

## 2026-12-10 - Intermezzo SEGUI, guida in DM, tre ganci (regole di Marco)
- art "segui": scritta SEGUI grande (Anton) nel colore accento, riga col motivo, pillola "+ Segui" disegnata a sinistra e freccia bianca animata che si disegna e oscilla verso il basso a sinistra (punta a y 1585, sopra il limite 1600), personaggio sorridente che guarda la freccia; la musica scende del 60% per la durata della scena (sfx pop + whoosh leggeri).
- art "dm": copertina della guida grande + aeroplanino che vola verso la pillola "Scrivimi LIBERA in DM" (LIBERA nel colore accento). La chiusa usa la stessa pillola: LINK IN BIO non compare piu' nei video nuovi.
- lockscreen con il giorno come terzo campo; bubbles con "step" (velocita' dei messaggi, 0,3 s nel gancio cosi' lo schermo non resta vuoto); spec "maxspeed" (1,08 = lettura quasi normale; i testi si accorciano invece di accelerare).
- Copertine 10/12 (tools/thumb.py dalui_chat, amare_nuova, andare_domenica): helper tface/torso/tphone/two_lines riusabili per volto cartoon con busto, telefono e titolo in corsivo.
- Pronuncia: nel solo testo parlato "Lìbera" con l'accento grafico; "DM" detto "di emme".

## 2026-12-11 - voce a lettura normale, cta animata, copertine nuove
- tools/motore3.py: nuovo campo spec "speed" (velocita' di partenza di Paola). I reel Libera di Amare usano "speed": 1.0 e "maxspeed": 1.05 (regola del prompt di Marco del 10/12 sera: voce al massimo 1,05). Nota: il commit 067236d dell'11/12 notte aveva portato il default a 1,15; il default resta 1,15 per chi non passa "speed", ma i reel di Libera di Amare passano 1,0 / 1,05 finche' Marco non conferma quale delle due regole vale.
- Le durate delle scene si calcolano sulla voce misurata a velocita' 1,0 (script di prova prima del render): cosi' nessuna parola tagliata e nessun "ATTENZIONE voce" senza accelerare.
- art "cta": la carta della CTA che la voce sta dicendo si illumina con un bordo nel colore accento (Salva, poi Condividi, poi Segui), cosi' la scena di ~7 s non e' piatta.
- tools/thumb.py: dalui_23 (LE 23. + lista chat con tocco su "Lui"), amare_cancella (CHI E' QUELLA? + bolla barrata + Elimina), andare_faccia (A FACCIA IN SU. + telefono sul cuscino con cerchi d'attesa); helper touch() per i cerchi di tocco (al posto di dita o mani).

## 2026-12-12 - contrasto della parola LIBERA, copertine nuove
- tools/motore3.py: sulla pillola crema "Scrivimi LIBERA in DM" e sulle icone della scena cta l'accento si scurisce quando e' chiaro (soglia somma RGB 450 invece di 600): con menta o giallo LIBERA ora si legge.
- tools/thumb.py: dalui_invia (MI MANCHI. + bozza e pulsante Invia con cerchio di tocco), amare_ancora (INSISTI O TI CHIUDI? + chat "Ancora con questa storia?" + pillole A/B), andare_passi (PASSI DA ME? + chat "Si', arrivo!" + biglietto dei piani barrati); helper phone_shadow.
- Durate delle scene calcolate sulla voce a velocita' 1,0 con margine 0,18 s (la voce Piper varia di qualche decimo a ogni generazione).
