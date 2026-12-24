# STILE VIGNETTE (Libera di Amare) - dal 15/12/2026
DAL 23/12 (Marco 22/12): niente caroselli; ogni giorno 2 reel vignette e 1 reel chat animata, chat a rotazione sulle guide: leggi FORMATI.md.
Marco ha mandato un reel di riferimento e ha scritto: "Io voglio dei video così per Libera di Amare d'ora in poi".
Motore: tools/vignette.py + tools/vignette.html. Modello: specs/vignette/000-modello-bias-conferma.json -> videos/2026-12-16-amare-cop.mp4.
Sostituisce motore3/motore4 per i reel nuovi.

## Cosa rende quel reel efficace (schema, non contenuti)
- Un solo meccanismo psicologico con il suo nome tra parentesi, spiegato con UN esempio concreto e un po' ironico.
- Fondo pastello vuoto, 1-3 personaggi fermi a figura intera, un oggetto alla volta. Niente scenari, niente effetti.
- Titolo in alto che dice a che punto siamo; sotto i piedi le parole, una alla volta, con quelle chiave in colore.
- A ogni frase cambia espressione, posa o oggetto (ogni 1-2,5 s). Nessuna richiesta prima della fine.
- Ordine: gancio col paradosso -> nome del meccanismo -> Esempio -> domanda/trabocchetto -> Come funziona -> Funziona davvero? (limite onesto) -> Il consiglio -> Segui.
Mai copiare personaggi, frasi o temi di quel profilo: il nostro cast e' originale.
DAL 17/12 (Marco): 28-32 s e 10-12 battute. Ordine compresso: gancio + promessa (0-3 s) -> nome del meccanismo -> esempio brevissimo -> domanda A/B con cartelli e pill "Scrivilo nei commenti" -> "Attenzione:" in una frase -> "Il consiglio:" (promessa mantenuta) -> Salvalo + Mandalo a <amica precisa> -> LIBERA in DM -> Segui con il tema del reel di domani -> ultima battuta che ripete titolo e scena del gancio (anello).
Nota motore: "cross" sopra un bubble non si vede (i fumetti stanno davanti); lanciare --foglio di piu' spec in parallelo la prima volta rompe il download della voce: lanciali uno dopo l'altro.

## Sfondo e copertina (Marco, 16/12/2026)
Lo sfondo riprende in modo tenue il colore della guida: amare = rosa bordeaux #f5d8dc, da-lui = azzurro blu #d5e3f4, andare = arancio chiaro #f8ddc0 (automatico dal campo guida, non usare "theme"). La copertina (thumbnail) e' obbligatoria in ogni reel e ha lo stesso sfondo.

## Cast fisso (sempre gli stessi: devono diventare riconoscibili)
lei (caschetto viola scuro, maglione lilla, ciondolo a cuore) = chi guarda; lui (barba, felpa azzurra); altra (capelli rame, vestito verde acqua); amica (ricci, fascia corallo, maglia gialla a righe).

## Spec
guida: amare | da-lui | andare (decide fondo, accento, copertina guida). speed 1.1 (tra 1.1 e 1.15).
cover: {title con \n e *parole*, sub, z corpo, y, scene}. battute: lista di frasi, 10-12, durata totale 28-32 s (Marco 17/12: mai oltre 32 s; circa 85-95 parole di say a speed 1.1).
Ogni battuta: say (parlato), cap (a schermo: STESSE parole, *chiave* in colore), title (resta finche' non cambia; "" lo toglie), sub, hold (pausa dopo), scene.
Elemento di scena: personaggio {"who","x","s","face","pose","look" -1..1,"hold" lens|flowers|pen|phone,"grey","talk","shake","walk","tilt"}; oggetto {"k","x","y","s",...}.
- "w": indice (da 0) della parola di cap su cui l'elemento compare. "then":[{"w":4,"face":"panic"}] cambia a meta' frase. "z":2 = davanti.
- Stesso personaggio (o stesso "id" per gli oggetti) in due battute di fila = si sposta con continuita'.
- Piedi a y 1330, s 0.95-1.1 con due personaggi (x 300-330 e 770), s 0.6 sotto un oggetto grande. Oggetti tra y 420 e 1250, x tra 130 e 950.
face: neutral happy smile smirk worry sad cry shock angry suspect love crazy calm side tired proud think panic shy
pose: idle hips hip up point pointl pointup think cross phone shrug give givel wave cheeks yay heart hug hugl search write
k: hearts heart brain(face:1) phone(head,msgs[[me|lui,testo]],mw,typing,note) post bubble(text,dir) cloud(text) clock sign(text) check cross lens question bulb board(items,mw) bin paper(text,fallw,dx,dy) notebook(cols,mw) balance(l,r,tilt) meter(keys[[s,v]],label) flowers calendar(n,label) siren eye door(open) moon lock(open) raincloud sun cup mirror suitcase hourglass slot arrow(rot) steps(items,mw) guide pill(text) profile save send text stars anger vending(press,empty,drop:secondi) pizza smoke(tostapane che fuma) photo(people:[{who,x,y,face,pose,s}],label: polaroid al tramonto) cinema(text) ticket(text) bucket(keys[[s,v]],leak:secondi,label: secchio bucato)
chat(head,status,avc,msgs[[me|lui,testo,ora,spunte]],mw,typing,draft,dw,send,h,wd,mz: finestra di chat grande per il reel "chat animata", vedi FORMATI.md; x 540 y 860 h 860) 
"z" e' anche la misura del testo di photo, cinema, ticket, bubble, cloud: per metterli davanti scrivili per ultimi, non usare "z":2
"mw" = parole su cui compaiono i singoli pezzi; "wd" = larghezza. Oggetto nuovo: aggiungi una funzione in PR (origine al centro, bordo 9 px) e scrivilo qui.

## Controllo
1. python3 tools/vignette.py spec.json foglio.png --foglio (15 s) e guardalo: niente oggetti sopra i volti, niente testo tagliato, nessuna battuta uguale alla precedente.
2. render (circa 1 minuto), copertina con --cover, poi tools/cover.py.
3. picco sotto -1 dBFS, parlato riletto. Parole straniere scritte come si dicono nel solo say ("laic", "bàias", "Lìbera").

24/12: nella chat il 4o elemento di un messaggio disegna le spunte accanto all'ora: 1 = due spunte blu (letto), 2 = due spunte grigie (consegnato). Es. ["me","Vieni?","21:03",1].
