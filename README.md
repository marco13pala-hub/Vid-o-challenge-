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

## Generatore video (senza voce)
`python3 tools/make_video.py spec.json out.mp4` crea un reel 1080x1920 con musica sintetizzata.
Stile grafico di riferimento: assets/stile-riferimento.png (video della zanzara). Vedi la docstring in tools/make_video.py per il formato di spec.json. Per usare la copertina vera metti assets/cover-amare.png, cover-da-lui.png, cover-andare.png (stesso formato verticale della guida). Servono Pillow e ffmpeg.
Ogni voce di queue.json ha anche "angolo": serve a non ripetere mai un'idea gia usata.

## WEBORA
Video del brand WEBORA (Instagram weborastore.it): cartella webora/ (motore, specifiche, video, istruzioni agente in webora/AGENTE.md). Separata dal progetto Liberadiamare.
