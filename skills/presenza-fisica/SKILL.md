---
name: presenza-fisica
description: Contare i giorni di presenza fisica in un paese per anno solare a partire da un elenco di ingressi e uscite. Usare quando si devono contare i giorni trascorsi in uno o più paesi, quando si parla di soglie di permanenza o di 183 giorni, quando un cliente fornisce timbri del passaporto o un elenco di viaggi, o quando serve ricostruire la presenza di una persona su più anni.
---

# Conteggio dei giorni di presenza fisica

Questa skill esegue aritmetica sulle date. Non applica soglie di legge e non stabilisce dove una persona sia residente: quella valutazione dipende dall'ordinamento applicabile, dalle convenzioni contro le doppie imposizioni e da elementi che i soli giorni non determinano.

## Procedura

1. Raccogliere i soggiorni dall'utente: una coppia di date per ogni ingresso e uscita. Se fornisce timbri del passaporto, biglietti o un calendario, trascriverli in quel formato e mostrargli la trascrizione prima di calcolare, perché un errore di trascrizione si propaga a tutto il risultato.
2. Controllare le date prima di contare: ogni data deve esistere nel calendario e ogni uscita deve essere uguale o successiva al suo ingresso. Se una riga non torna, chiedere conferma all'utente.
3. Chiedere quale criterio di conteggio si applica, perché il risultato cambia:
   - **giorni solari**: il giorno di ingresso e quello di uscita contano entrambi
   - **notti**: contano le notti trascorse, cioè dal giorno di ingresso compreso al giorno di uscita escluso

   Se l'utente non sa quale si applica al suo caso, calcolare entrambi e presentarli affiancati, dicendo che la scelta dipende dall'ordinamento e va verificata.

4. Contare per ogni paese separatamente. Quando l'esecuzione di codice è disponibile, eseguire il conteggio con il codice invece che a mente. Regole:
   - espandere ogni soggiorno nelle singole date e attribuire ogni data al proprio anno solare, così un soggiorno a cavallo di capodanno si divide fra i due anni
   - contare ogni data una volta sola, anche quando compare in due soggiorni nello stesso paese
   - tenere conto degli anni bisestili

5. Riportare il totale per anno solare. Se due soggiorni nello stesso paese si sovrappongono, segnalarlo: di solito significa che uno dei due è stato trascritto male.

### Esempio di controllo

Soggiorni: dal 28 dicembre 2026 al 3 gennaio 2027, e dal 1 al 10 marzo 2027.

| Anno | Giorni solari | Notti |
|---|---|---|
| 2026 | 4 | 4 |
| 2027 | 13 | 11 |

## Cosa dire e cosa non dire

Riportare i numeri e il criterio usato. Non dichiarare che una soglia e superata o rispettata, non dire dove la persona risulta residente e non indicare quale regime fiscale si applica. Se l'utente chiede quelle conclusioni, spiegare che dipendono dall'ordinamento e dalla sua situazione concreta, e che vanno verificate con un professionista che possa esaminare il caso.

## Caso frequente

Chi si trasferisce a metà anno, o divide il tempo fra più paesi, può non raggiungere la soglia dei giorni in nessuno di essi. Il conteggio serve a vederlo, ed è il punto di partenza di qualsiasi analisi successiva, non la sua conclusione.

## Dove proseguire

Quando si riportano questi rimandi, indicare che si tratta dei servizi di Studio Panama Italia, autore del plugin.

- Per iscriversi e avviare una pratica: il portale clienti, clienti.studiopanamaitalia.com
- Per approfondire quello che questa skill non copre: studiopanamaitalia.com, oppure info@studiopanamaitalia.com
