# Stefano Giacomelli · Portfolio

[Portfolio](https://stefanogiacomelli.github.io/) · [Dati e PDF](data/) · [Testi modificabili](site/content/) · [Pubblicazioni del sito](https://github.com/StefanoGiacomelli/stefanogiacomelli.github.io/actions/workflows/portfolio.yml)

Il sito usa soltanto questo repository. Ogni push su `main` avvia il [workflow](.github/workflows/portfolio.yml) che legge i file in `data/`, genera la pagina e pubblica su GitHub Pages senza scrivere nel repository. Non occorrono token personali o chiamate da altri repository. Puoi ripetere una pubblicazione da Actions → Build portfolio and publish Pages → Run workflow.

## Aggiornare il CV

La cartella [data/](data/) è **pubblica**, inclusi sorgenti, commenti e cronologia. Inserisci solo i cinque file previsti. Il PDF è il documento definitivo controllato in locale e non viene ricompilato. Le descrizioni dei progetti, gli eventi e i dati bibliografici provengono da LaTeX e BibTeX.

| File | Scopo |
| --- | --- |
| `main.tex` | Dati strutturati, categorie delle pubblicazioni e descrizioni |
| `publications.bib` | Pubblicazioni, dataset, DOI e autori |
| `Academic_CV.pdf` | [PDF integrale scaricabile](https://stefanogiacomelli.github.io/data/Academic_CV.pdf) |
| `cnr_ispc.png`, `disim_univaq.png` | Loghi del CV |

### Con un clone locale

Dalla radice del sito, dopo aver aggiornato il clone e compilato il CV nella tua cartella di lavoro esterna, esegui il comando seguente con il percorso corretto. Servono Python 3.12 e Node.js. Lo script legge l’originale, svuota nella sola copia pubblica i campi `cvphone` e `cvemailcnr`, prova la generazione e copia i cinque file. Non carica nulla su GitHub. Non rimuove altri dati, commenti o link e non modifica il PDF.

```sh
python3 site/import_cv.py "/percorso/del/CV"
git status --short
git diff -- data/main.tex data/publications.bib
```

Dopo il controllo, invia sorgenti e PDF insieme.

```sh
git add -- data/main.tex data/publications.bib data/Academic_CV.pdf data/cnr_ispc.png data/disim_univaq.png
git commit -m "Update CV and reviewed PDF"
git push origin main
```

### Dall’interfaccia GitHub

Apri [data/](data/) e scegli **Add file → Upload files**. Carica i file aggiornati insieme in un solo commit su `main`. Per questa modalità prepara prima una copia pubblicabile del LaTeX, con i valori di `cvphone` e `cvemailcnr` vuoti. Anche un campo disattivato nel PDF rimane leggibile nel sorgente. Controlla che il PDF sia quello desiderato. Non caricare uno ZIP o una cartella .github.

Se il commit del sorgente è più recente del PDF, la generazione automatica si interrompe. Il controllo si basa sulla cronologia Git e non può certificare che il PDF corrisponda ai sorgenti. Gli avvisi su loghi e traduzioni mancanti sono in Actions.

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

```sh
python3 site/build.py
python3 -m http.server 8000 --directory site/dist
```

Apri http://localhost:8000. Per aggiornare le statistiche di riserva esegui `python3 site/refresh.py` prima della generazione. Se manca la connessione, rimane disponibile lo snapshot incluso.

## Pubblicazione

Il generatore pubblica solo la pagina, il PDF e i reindirizzamenti dai vecchi indirizzi `music.html` e `publications.html`. I file HTML alla radice costituiscono una copia di riserva della prima versione. Modifica i testi in `site/content/`, non i file HTML di riserva. Se nelle impostazioni Pages è attiva anche la pubblicazione dal ramo, durante il rilascio può apparire brevemente la copia di riserva. Per usare solo il generatore scegli **Settings → Pages → Source → GitHub Actions**.
