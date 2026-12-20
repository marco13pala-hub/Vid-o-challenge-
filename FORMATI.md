# MIX DI FORMATI (Marco, 20/12/2026) - dal 21/12/2026
Marco: "mettendo video sempre con la stessa trama si bloccano di views. Quindi variamo: un carosello, un reel come quelli di adesso e un altro reel con un altro stile. Le linee guida non cambiano ma variamo con i contenuti."
Ogni giorno 3 contenuti, uno per guida, con 3 formati diversi:
1. CAROSELLO (post Instagram a piu' immagini) - tools/carosello.py
2. REEL VIGNETTE (come ora) - tools/vignette.py, VIGNETTE.md
3. REEL CHAT ANIMATA (stile scelto da Marco il 20/12) - tools/vignette.py con l'oggetto "chat", vedi sotto
## Rotazione (i formati girano sulle guide ogni giorno; orari invariati: 09:00 da Lui, 15:00 Amare, 20:00 Andare)
- Giorno A (21/12, 24/12, 27/12...): da Lui = carosello | Amare = vignette | Andare = chat
- Giorno B (22/12, 25/12, 28/12...): da Lui = chat | Amare = carosello | Andare = vignette
- Giorno C (23/12, 26/12, 29/12...): da Lui = vignette | Amare = chat | Andare = carosello
Regola: giorni dal 21/12 modulo 3 (0 = A, 1 = B, 2 = C).
## Variare la trama (non solo il formato)
Mai la stessa ossatura due giorni di fila nello stesso formato. Angoli da far girare: storia di coppia ironica con colpo di scena; lista "3 segnali / 3 errori"; mito contro realta'; POV di lei; "cosa direbbe un'amica"; prima e dopo (stessa scena rifatta bene); la frase sbagliata contro la frase giusta. Restano fissi: un meccanismo reale con nome e fonte, un consiglio pratico, onesta', richieste solo in chiusura.
## Carosello
- STILE (Marco, 20/12): CARTONE (stesso cast e sfondo delle vignette, niente foto), ma con SCENE REALISTICHE (momenti quotidiani credibili, non gag assurde) e SCRITTE CHE FANNO RIFLETTERE e CHIAMANO IN CAUSA CHI LEGGE: seconda persona, frasi brevi e taglienti che fanno dire "sta parlando di me" (es. "Non ti manca lui. Ti manca chi eri quando speravi.", "Non cerchi lui. Cerchi la prova che era vero."). Il testo e' il protagonista (title grande, z 80-100), la scena lo accompagna (lei con l'espressione giusta, un oggetto). Niente battute comiche nel carosello: tono intimo e diretto. Modello: specs/caroselli/000-modello-carosello.json.
- 6-8 slide 1080x1350 (4:5). Spec in specs/caroselli/AAAA-MM-GG-<guida>.json: {"guida", "slides":[cover-like {title, sub, z, y, scene}]}. Render: python3 tools/carosello.py spec.json thumbs/caroselli/AAAA-MM-GG-<guida>/ --foglio foglio.png; guarda il foglio e ogni slide a piena grandezza. Tieni tutto tra y 330 e 1590 (titolo y 400-450).
- Slide 1 = copertina: gancio grande (stesse regole della copertina dei reel: personaggi con espressione chiara, sfondo della guida, mai uguale alla precedente) e una promessa ("scorri: alla fine la frase da dire").
- Slide centrali: una frase che fa riflettere per slide (max 18 parole), che sale verso la verita' scomoda: nome del meccanismo, esempio in 2-3 slide che salgono di tono, slide domanda A/B ("Tu sei A o B? Scrivilo nei commenti"), "Attenzione:" (limite onesto), "Il consiglio:" (promessa mantenuta). Per testo in piu' usa oggetti paper / sign / steps / board / phone / chat.
- Ultima slide: Salvalo + Mandalo a <persona precisa>, "Scrivimi LIBERA in DM" con la guida (oggetto guide), Segui con il tema vero di domani.
- Niente voce ne' durata; resta l'etichetta IA. Buffer: ogni slide upload_asset (URL raw con SHA, nome slide-01.png...), poi create_post con assets [{image:{id, metadata:{altText}}}...] nell'ordine, metadata.instagram {type "post", shouldShareToFeed true, isAiGenerated true}. Verifica nella risposta numero e ordine delle immagini ed etichetta. Se Buffer rifiuta il carosello, al suo posto fai un reel vignette della stessa guida e avvisa Marco.
- Didascalia: stesse regole del punto 7 del prompt (gancio, meccanismo, domanda, LIBERA, Salvalo/Condividilo/Seguimi, 3-5 hashtag).
## Reel chat animata
- Stesse regole dei reel (Paola 1.1, 28-32 s misurati con ffprobe, 10-12 battute, ciclo aperto, A/B, anello, copertina con --cover e tools/cover.py, -cop.mp4, thumbnailOffset 100, etichetta IA).
- Scena: oggetto "chat" (vedi VIGNETTE.md) al centro, x 540 y 860 h 860 (fino a y 1290: le parole a tempo stanno sotto), stesso "id" in tutte le battute per farla scorrere. I messaggi arrivano a tempo con "mw"; i vecchi con null. "typing":1 = tre puntini, "status":"sta scrivendo..." in colore, "draft" = messaggio che lei scrive nella barra (lettera per lettera da "dw"), "send":1 = tasto attivo.
- La chat e' la protagonista: al massimo un personaggio piccolo (s 0.55) in un angolo per una reazione. Le battute di spiegazione (nome del meccanismo, Attenzione, consiglio) possono mostrare la chat con un messaggio nuovo o con la frase giusta scritta nel draft. Chiusura come le vignette (save/send, guide, profile).
- Nomi nella chat: inventati e diversi ogni volta (mai nomi di persone reali famose).
## Apprendimento
In metrics.csv la colonna format vale carosello | vignette | chat. Confronta i tre formati solo dopo almeno 3 contenuti per formato; Buffer per i caroselli non da' il tempo di visione: confronta views, ER, salvataggi, condivisioni.
