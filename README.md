# Stefano Giacomelli · Portfolio

La versione corrente è in [site](site/), con i [testi modificabili](site/content/) separati dai dati del CV. I file pubblici alla radice sono una copia del primo rilascio. Il generatore pubblica su Pages senza riscrivere il ramo main. Modifica solo i file in site/. La configurazione è in [.github/workflows/portfolio.yml](.github/workflows/portfolio.yml).

## Aggiornamenti

1. Lavora sul CV nel repository privato Academic_CV. Carica insieme sulla sua radice main.tex, publications.bib, Academic_CV.pdf e i due loghi cnr_ispc.png e disim_univaq.png. Puoi lasciare invariati i file già presenti che non hai modificato. Usa un solo commit su main per sorgenti e PDF approvato. Lo ZIP è solo per il trasferimento locale.
2. Il workflow privato avvia il deploy tramite cv-updated. Qualunque modifica al ramo main del sito rigenera la pagina. Per ripetere una pubblicazione usa Actions → Build portfolio and publish Pages → Run workflow su main.
3. Controlla eventuali avvisi in Actions. Il PDF viene copiato senza ricompilarlo. Se main.tex o publications.bib sono più recenti del PDF, la generazione si ferma. Questa verifica riguarda i commit e non può certificare che il PDF provenga dai sorgenti corretti.
4. Si pubblicano solo index.html, data/Academic_CV.pdf e i reindirizzamenti da publications.html e music.html. I file già presenti nella cronologia del vecchio sito restano pubblici. Non copiare sorgenti privati nel repository del sito.

## Modifiche manuali

Usa i file in site/content. Non modificare la pagina generata.

- intro.json contiene la presentazione, i ruoli e i testi delle sezioni software e musica.
- bio.en-US.txt e bio.it.txt contengono sei paragrafi per lingua, separati da una riga vuota.
- repositories.json sceglie le schede e il loro ordine. Ogni slug corrisponde al nome su GitHub e paper alla chiave BibTeX.
- projects.json collega i titoli completi a loghi, istituzioni e link. Le descrizioni sono lette direttamente dal CV.
- events.json stabilisce titolo, ordine, categoria e traduzione dei crediti. La chiave è la coppia evento e data. I valori live, inst e rec identificano concerti, installazioni e produzioni.
- awards.json contiene i testi editoriali dei premi, associati per titolo. Ricontrolla i testi personalizzati se il CV cambia.
- Le nuove voci senza una scheda usano l'inglese del CV, senza loghi dedotti. Gli eventi privi di categoria restano visibili nel filtro All. La lista starred in site/make.py seleziona le pubblicazioni in evidenza. Le categorie sono assegnate in main.tex con addtocategory. La mappa dei loghi delle pubblicazioni è in site/identity.py.
- I testi di interfaccia e i collegamenti sono in site/body, site/assemble.py e site/identity.py. Per la parte grafica vedi site/newfx, site/style e i CSS. Le attribuzioni sono in site/logos.txt e site/oct-license.

## Prova locale

Con Python 3.12 e Node.js, dalla radice del sito con Academic_CV in una directory sorella, esegui

```sh
python3 site/build.py ../Academic_CV
python3 -m http.server 8000 --directory site/dist
```

Per aggiornare le statistiche di riserva esegui python3 site/refresh.py prima della generazione. Se manca la connessione, rimane disponibile lo snapshot incluso.

Il workflow pubblico usa CV_REPO_TOKEN con lettura sul solo Academic_CV. Quello privato usa WEBSITE_DEPLOY_TOKEN per inviare la notifica al repository del sito. Non inserire mai i valori nei file. Per evitare la seconda pubblicazione automatica del ramo, seleziona GitHub Actions in Settings → Pages → Source. Se la notifica riceve un errore 403 controlla il permesso Contents (write) del token sul solo repository del sito. Finché la notifica non funziona, avvia manualmente il workflow del sito dopo aver aggiornato il CV. Se la generazione fallisce GitHub mantiene la versione pubblicata in precedenza. Per annullare una modifica ripristina i file nel repository interessato in un nuovo commit, ricontrolla il PDF e verifica il deploy.
