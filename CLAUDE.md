# Match Analyst Pro: note per Claude

Aggiornata al 01/01/2027.

## Cos'è
App per analizzare le scommesse sulla Serie A. Scelta la partita, il mercato e la quota, dice probabilità, value bet, margine del bookmaker, verdetto e stake.

- Sito: https://matteoguasconi.github.io/match-analyst-pro/
- Repository: `matteoguasconi/match-analyst-pro`, ramo `main`. Ogni modifica a `main` va online con GitHub Pages in un minuto circa.

## File
| File | A cosa serve |
|---|---|
| `index.html` | Tutta l'app: grafica, motore e logica. Si modifica direttamente |
| `data/corrente.csv`, `data/precedente.csv` | Risultati e statistiche delle due stagioni |
| `data/prossime.csv` | Prossime partite con quote medie Over/Under 2,5 e 1X2 |
| `.github/workflows/aggiorna-dati.yml` | Scarica i dati da football-data.co.uk tre volte al giorno, senza usare Claude |
| `sw.js`, `manifest.webmanifest`, `icona-*.png`, `font/` | Installazione su telefono e carattere Archivo |
| `sviluppo/prova.py` | Prova l'app in un browser. Da lanciare prima di pubblicare |
| `sviluppo/verifica-motore.js` | Confronta previsioni e realtà. Da lanciare se si tocca il motore |

## Mercati
- Automatici: gol, corner, cartellini, tiri, tiri in porta. Per partita intera o per squadra, Over e Under.
- "Chi di più" (1X2) su corner, tiri e tiri in porta: casa, X, trasferta. Se finisce pari e non si è giocata la X, la giocata è persa.
- Giocatori, con dati inseriti a mano e mai testati: tiri in porta, falli commessi, falli subiti, parate.

## Motore
- Forza di attacco e difesa di ogni squadra, con più peso alle partite recenti, sul livello del campionato in quel momento. Poisson, oppure binomiale negativa se i dati sono più dispersi.
- Parametri in `PARAMS`: `K` prudenza, `H` emivita in partite, `W` emivita del livello del campionato, `phi` e `phiT` dispersione per totale e squadra. I corner non hanno `W`: con quella correzione peggioravano.
- Gol: il totale è per l'85% dalle quote medie Over/Under 2,5 e per il 15% dal motore (`PESO`). La divisione tra le squadre usa le quote 1X2 con lo stesso peso. Così cessioni e infortuni noti entrano da soli.
- Orari: la fonte usa l'ora inglese, l'app aggiunge un'ora.

## Cosa dicono i test
- Le probabilità sono credibili: nei mercati di squadra previsione e realtà sono vicine.
- Over/Under 2,5: su 540 partite il motore da solo NON batte il mercato (errore 0,2515 contro 0,247). Nessuna prova di guadagno.
- Motore da solo, sulle giocate scelte: troppo ottimista di circa 9 punti.
- Corner, tiri e cartellini: mancano le quote storiche, quindi non si sa se battono il bookmaker.
- Corner 2026/27: ne escono circa 0,8 a partita più del previsto. Prudenza sugli Under.
- Dopo una cessione le partite nuove pesano poco: dopo 5 partite il 10% sui gol e il 19% sui tiri.
- "Chi di più": buono su tiri, tiri in porta e corner (1.300 partite).

## Già provato e scartato
- Expected goals: non migliorano le stime.
- Goal/No Goal, Multigol 2-4, Pari/Dispari, gol per tempo: non meglio della media del campionato.
- 1X2 finale: il mercato stima meglio. Chi fa più cartellini: debole.
- Falli di squadra: funzionano, ma non richiesti.
- API-Football gratuita: solo stagioni 2022-2024, niente campionato in corso.
- Highlightly: gratis, 100 richieste al giorno, dati dei giocatori completi. Da verificare con una chiave se copre la stagione 2026/27. Rimandata.

## Dati salvati nel browser
Giocate, bankroll, soglie, assenti e correzioni rosa stanno solo nel browser usato (chiavi `matchAnalystData_*`). Il backup dal Registro contiene solo le giocate. Non cambiare i nomi delle chiavi: si perderebbero i dati.

## Come lavorare
1. `git pull`: i dati si aggiornano da soli più volte al giorno.
2. Modifica `index.html`.
3. Se tocchi il motore, lancia `verifica-motore.js` prima e dopo. Pubblica solo se l'errore scende anche fuori dalla taratura.
4. Lancia `python3 sviluppo/prova.py` e guarda le schermate.
5. Commit e push su `main`, poi controlla il sito.
6. Mai chiavi o password nel repository: è pubblico.
