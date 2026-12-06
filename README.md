# Vid-o-challenge-
Video automatici

## Come funziona
- I video (.mp4) stanno nella cartella `videos/`.
- `queue.json` elenca i video da pubblicare, in ordine, con didascalia e stato.
- Un agente prende il prossimo video con stato `da_pubblicare`, lo mette in coda su Buffer (Instagram) e lo segna `programmato`.

## Formato di una voce in queue.json
{ "file": "reel-001.mp4", "didascalia": "testo", "stato": "da_pubblicare" }

Il link diretto di un video e: base_url + file.
Limite GitHub: max 100 MB per file.
