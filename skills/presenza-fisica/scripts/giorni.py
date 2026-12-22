#!/usr/bin/env python3
"""Conta i giorni di presenza fisica per anno solare a partire da un elenco di soggiorni.

Input: file di testo, una riga per soggiorno, nel formato
    AAAA-MM-GG,AAAA-MM-GG      (data di ingresso, data di uscita)
Righe vuote e righe che iniziano con # vengono ignorate.

Due criteri di conteggio, perché non tutti gli ordinamenti contano allo stesso modo:
    --criterio giorni-solari  (default)  il giorno di ingresso e quello di uscita contano entrambi
    --criterio notti                     conta le notti trascorse, cioe uscita meno ingresso

Il criterio corretto dipende dall'ordinamento applicabile e va verificato caso per caso.
Questo script esegue solo l'aritmetica e non applica alcuna soglia di legge.
"""

import argparse
import sys
from datetime import date, timedelta


def leggi_soggiorni(percorso):
    soggiorni = []
    with open(percorso, encoding="utf-8") as f:
        for numero, riga in enumerate(f, start=1):
            riga = riga.strip()
            if not riga or riga.startswith("#"):
                continue
            parti = [p.strip() for p in riga.split(",")]
            if len(parti) != 2:
                sys.exit(f"Riga {numero}: servono due date separate da virgola, trovato: {riga!r}")
            try:
                ingresso = date.fromisoformat(parti[0])
                uscita = date.fromisoformat(parti[1])
            except ValueError as e:
                sys.exit(f"Riga {numero}: data non valida ({e})")
            if uscita < ingresso:
                sys.exit(f"Riga {numero}: la data di uscita precede quella di ingresso")
            soggiorni.append((ingresso, uscita, numero))
    if not soggiorni:
        sys.exit("Nessun soggiorno nel file.")
    return soggiorni


def segnala_sovrapposizioni(soggiorni):
    ordinati = sorted(soggiorni)
    avvisi = []
    for (i1, u1, n1), (i2, u2, n2) in zip(ordinati, ordinati[1:]):
        if i2 <= u1:
            avvisi.append(
                f"  righe {n1} e {n2}: {i1}/{u1} e {i2}/{u2} si sovrappongono, i giorni comuni sono contati una volta sola"
            )
    return avvisi


def conta(soggiorni, criterio):
    giorni = set()
    for ingresso, uscita, _ in soggiorni:
        durata = (uscita - ingresso).days + (0 if criterio == "notti" else 1)
        giorni.update(ingresso + timedelta(days=n) for n in range(durata))
    per_anno = {}
    for giorno in giorni:
        per_anno[giorno.year] = per_anno.get(giorno.year, 0) + 1
    return per_anno


def main():
    p = argparse.ArgumentParser(description="Giorni di presenza fisica per anno solare.")
    p.add_argument("file", help="file dei soggiorni, una riga ingresso,uscita")
    p.add_argument(
        "--criterio",
        choices=["giorni-solari", "notti"],
        default="giorni-solari",
        help="criterio di conteggio (default: giorni-solari)",
    )
    args = p.parse_args()

    soggiorni = leggi_soggiorni(args.file)
    avvisi = segnala_sovrapposizioni(soggiorni)
    per_anno = conta(soggiorni, args.criterio)

    etichetta = "giorni solari, ingresso e uscita inclusi" if args.criterio == "giorni-solari" else "notti trascorse"
    print(f"Criterio: {etichetta}")
    print(f"Soggiorni letti: {len(soggiorni)}\n")
    print(f"{'Anno':<8}{'Giorni':>8}")
    print("-" * 16)
    for anno in sorted(per_anno):
        print(f"{anno:<8}{per_anno[anno]:>8}")
    print("-" * 16)
    print(f"{'Totale':<8}{sum(per_anno.values()):>8}")

    if avvisi:
        print("\nAvvisi:")
        for a in avvisi:
            print(a)


if __name__ == "__main__":
    main()
