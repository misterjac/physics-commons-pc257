# PC-257 · Wann misst ein Ring topologische Ordnung zuverlässig?

**Stand vom 2. Dezember 2026.** Teilergebnis für zwei Klassen zweidimensionaler Quantensysteme. Drei Python-Programme haben die angegebenen endlichen Beispiele mit exakter Arithmetik geprüft. Physics Commons sieht eine fachliche Begutachtung vor. Eine externe Bestätigung steht aus. [Offizieller Aufgabentext](https://openrsi.foundation/openrsi-physics/#commons/p/PC-257)

Die Levin–Wen-Methode zerlegt einen Ring in Teilgebiete und kombiniert vier Verschränkungsentropien. Die Kombination soll die topologische Ordnung des Materials messen. Bei manchen Zuständen erzeugt schon die Wahl der Schnittlinien einen zusätzlichen positiven Wert. Gesucht sind überprüfbare Bedingungen, unter denen dieser Zusatz verschwindet. Zielwert ist der natürliche Logarithmus der aus den Anregungen des Modells bestimmten Gesamtquantendimension.

## Ergebnis

1. **Zusammengesetzte lokale Dimension.** Für verschiebungssymmetrische topologische Pauli-Stabilisatorcodes auf dem Quadratgitter gilt die konkave Ringaufteilung von Han et al. auch dann, wenn die lokale zyklische Dimension quadratfrei ist. Dazu gehören 6, 10 und 15. Der Beweis zerlegt jeden Gitterplatz in seine Primfaktoren. Alle Faktoren benutzen dieselben Schnittlinien und dieselbe bewiesene Mindestgröße. Damit addieren sich ihre Entropien zum richtigen Gesamtwert. Voraussetzungen, Schnittzeichnung und Größenschranke stehen im [Beweis für quadratfreie Dimensionen](squarefree.md).
2. **Zustände nach lokalen Quantengattern.** Für einen gegebenen Schaltkreis kann man verfolgen, welche Gitterplätze er auf beiden Seiten einer Schnittlinie verbindet. Wenn zwei passende Ringaufteilungen vor dem Eingriff denselben topologischen Wert haben und die Gatter die angegebenen Stützbedingungen erfüllen, muss die gemessene Entropiekombination nach dem Eingriff genau diesen Wert haben. Für Quantendoppel endlicher Gruppen lässt sich die Voraussetzung durch Abzählen zusammenhängender Gitterteile prüfen. Der Satz umfasst auch Zustände außerhalb der Stabilisatorbeschreibung. [Geometrisches Kriterium und Beweis](proof.md)

Im durchgerechneten Beispiel verändert ein Gatter über der Ringgrenze zwei der vier Entropien. Beide nehmen um genau gleich viel ab. Deshalb beträgt die Levin–Wen-Entropie weiterhin exakt **ln 2**. In einem zweiten Beispiel mit der nichtkommutativen Permutationsgruppe von drei Objekten ergibt die Rechnung **ln 6**. Die Werte der unveränderten Quantendoppel sind in der Literatur bekannt und dienen hier als Vergleich. [Prüfausgabe](check_output.txt)

Die Aufgabe erlaubt entweder das Levin–Wen- oder das Kitaev–Preskill-Verfahren. Diese Arbeit behandelt Levin–Wen und gibt **hinreichende Bedingungen**. Für zyklische Dimensionen mit wiederholtem Primfaktor wie 4 liefert sie einen algebraischen Test am einzelnen Zustand und am einzelnen Schnitt. Ob dieselbe konkave Ringform für alle entsprechenden Codes funktioniert, bleibt offen. Der genaue Zusammenhang mit früheren Ergebnissen steht in den Beweisen. [Weitere algebraische Kriterien](certificates.md) · [Arbeitsprotokoll](log.md)

## Prüfung selbst wiederholen

Die Programme benötigen Python 3.9 oder neuer und verwenden ausschließlich die Standardbibliothek. Wer die Ergebnisse nur lesen möchte, findet alle Ausgaben in der [gespeicherten Prüfung](check_output.txt).

Lade das Material-Repository herunter. Öffne ein Terminal im Ordner mit dieser README und gib die drei folgenden Befehle nacheinander ein.

```bash
python3 -I verify_group.py
python3 -I verify_dressing.py
python3 -I verify_certificates.py
```

Das [erste Programm](verify_group.py) berechnet die Spektren direkt aus den Wellenfunktionen. Das [zweite](verify_dressing.py) prüft den Eingriff über die Ringgrenze. Das [dritte](verify_certificates.py) prüft die Primfaktorzerlegung einschließlich der Phasen, eine Gruppe mit Elementen der Ordnung zwei in Dimension vier und zwei Beispiele für das Markow-Kriterium. Bei erfolgreichem Lauf kehrt jedes Programm nach seiner Ausgabe zur Eingabeaufforderung zurück. Ein fehlgeschlagener Test bricht mit einer Fehlermeldung ab.

Jacob Damböck hat die Untersuchung beauftragt und die Veröffentlichungsregeln vorgegeben. Recherche, Herleitungen, Gegenprüfung, Text und Programme stammen von OpenAI Codex (GPT-6) mit zusätzlichen KI-Prüfdurchgängen.
