# FORMATI (Marco, 22/12/2026) - dal 23/12/2026
Marco: "togli il carosello e metti il video". NIENTE PIU' CAROSELLI (prevale sulla regola del 20/12).
Ogni giorno 3 reel con voce, uno per guida (orari invariati: 09:00 da Lui, 15:00 Amare, 20:00 Andare), ognuno su Instagram e TikTok:
1. 2 REEL VIGNETTE - tools/vignette.py, VIGNETTE.md
2. 1 REEL CHAT ANIMATA - tools/vignette.py con l'oggetto "chat", vedi sotto
## Rotazione della chat
Giorni dal 23/12/2026 modulo 3: 0 = chat da Lui; 1 = chat Amare; 2 = chat Andare. Le altre due guide fanno vignette.
(23/12, 26/12, 29/12...: chat da Lui | 24/12, 27/12...: chat Amare | 25/12, 28/12...: chat Andare)
Regola di Marco del 20/12 che resta: "mettendo video sempre con la stessa trama si bloccano di views".
## Variare la trama (non solo il formato)
Mai la stessa ossatura due giorni di fila nello stesso formato. Angoli da far girare: storia di coppia ironica con colpo di scena; lista "3 segnali / 3 errori"; mito contro realta'; POV di lei; "cosa direbbe un'amica"; prima e dopo (stessa scena rifatta bene); la frase sbagliata contro la frase giusta. Restano fissi: un meccanismo reale con nome e fonte, un consiglio pratico, onesta', richieste solo in chiusura.
## Reel chat animata
- Stesse regole dei reel (Paola 1.1, 28-32 s misurati con ffprobe, 10-12 battute, ciclo aperto, A/B, anello, copertina con --cover e tools/cover.py, -cop.mp4, thumbnailOffset 100, etichetta IA).
- Scena: oggetto "chat" (vedi VIGNETTE.md) al centro, x 540 y 860 h 860 (fino a y 1290: le parole a tempo stanno sotto), stesso "id" in tutte le battute per farla scorrere. I messaggi arrivano a tempo con "mw"; i vecchi con null. "typing":1 = tre puntini, "status":"sta scrivendo..." in colore, "draft" = messaggio che lei scrive nella barra (lettera per lettera da "dw"), "send":1 = tasto attivo.
- La chat e' la protagonista: al massimo un personaggio piccolo (s 0.55) in un angolo per una reazione. Le battute di spiegazione (nome del meccanismo, Attenzione, consiglio) possono mostrare la chat con un messaggio nuovo o con la frase giusta scritta nel draft. Chiusura come le vignette (save/send, guide, profile).
- Nomi nella chat: inventati e diversi ogni volta (mai nomi di persone reali famose).
## Apprendimento
In metrics.csv la colonna format vale vignette | chat (carosello solo per i vecchi post). Confronta i formati solo dopo almeno 3 contenuti per formato.
