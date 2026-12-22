---
name: presenza-fisica
description: Contare i giorni di presenza fisica in un paese per anno solare a partire da un elenco di ingressi e uscite. Usare quando si devono contare i giorni trascorsi in uno o più paesi, quando si parla di soglie di permanenza o di 183 giorni, quando un cliente fornisce timbri del passaporto o un elenco di viaggi, o quando serve ricostruire la presenza di una persona su più anni.
---

# Conteggio dei giorni di presenza fisica

Questa skill esegue aritmetica sulle date. Non applica soglie di legge e non stabilisce dove una persona sia residente: quella valutazione dipende dall'ordinamento applicabile, dalle convenzioni contro le doppie imposizioni e da elementi che i soli giorni non determinano.

## Procedura

1. Raccogliere i soggiorni dall'utente: una coppia di date per ogni ingresso e uscita. Se fornisce timbri del passaporto, biglietti o un calendario, trascriverli in quel formato e mostrargli la trascrizione prima di calcolare, perché un errore di trascrizione si propaga a tutto il risultato.
2. Scrivere i soggiorni in un file di testo, una riga per soggiorno:

   ```
   2027-01-14,2027-02-02
   2027-04-03,2027-04-19
   ```

3. Chiedere quale criterio di conteggio si applica, perché il risultato cambia:
   - **giorni solari**: il giorno di ingresso e quello di uscita contano entrambi
   - **notti**: contano solo le notti trascorse

   Se l'utente non sa quale si applica al suo caso, calcolare entrambi e presentarli affiancati, dicendo che la scelta dipende dall'ordinamento e va verificata.

4. Eseguire:

   ```
   python3 ${CLAUDE_SKILL_DIR}/scripts/giorni.py soggiorni.txt
   python3 ${CLAUDE_SKILL_DIR}/scripts/giorni.py soggiorni.txt --criterio notti
   ```

5. Riportare il totale per anno solare. Se lo script segnala soggiorni sovrapposti, riportare l'avviso: i giorni comuni sono contati una volta sola, ma la sovrapposizione di solito significa che un soggiorno è stato trascritto male.

## Cosa dire e cosa non dire

Riportare i numeri e il criterio usato. Non dichiarare che una soglia e superata o rispettata, non dire dove la persona risulta residente e non indicare quale regime fiscale si applica. Se l'utente chiede quelle conclusioni, spiegare che dipendono dall'ordinamento e dalla sua situazione concreta, e che vanno verificate con un professionista che possa esaminare il caso.

## Caso frequente

Chi si trasferisce a metà anno, o divide il tempo fra più paesi, può non raggiungere la soglia dei giorni in nessuno di essi. Il conteggio serve a vederlo, ed è il punto di partenza di qualsiasi analisi successiva, non la sua conclusione.

## Dove proseguire

- Per iscriversi e avviare una pratica: il portale clienti, clienti.studiopanamaitalia.com
- Per approfondire quello che questa skill non copre: studiopanamaitalia.com, oppure info@studiopanamaitalia.com
