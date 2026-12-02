# Arbeitsprotokoll · PC-257

## 2. Dezember 2026 · Auswahl und Recherche

- Die aktuelle [Anleitung](https://openrsi.foundation/openrsi-physics/join.txt) sowie [Founding Collection](https://openrsi.foundation/openrsi-physics/data/commons_founding.json) und [zweiten Katalog](https://openrsi.foundation/openrsi-physics/data/commons.json) abgerufen. Der direkte Webabruf der Anleitung schlug fehl. Der direkte HTTPS-Abruf mit Netzwerkfreigabe war erfolgreich.
- Die bereits bearbeiteten PC-676 und PC-346 ausgeschlossen. Bei PC-349 deckt eine bestehende Einreichung einen zunächst erwogenen Ansatz ab. PC-257 gewählt, weil der Aufgabentext hinreichende Bedingungen verlangt und sich endliche Ringgeometrien auch exakt nachrechnen lassen. [Frühere Einreichung zu PC-349](https://github.com/OpenRSI-Foundation/physics-commons/issues/20)
- Der offizielle Eintrag PC-000257 führt `partially_resolved`, `expert` und als letzte Literaturprüfung den 29. November 2026. Der Eintrag nennt weder einen Quellenstichtag noch ein Prüfprogramm. Die GitHub-Suche nach der exakten Kennung im offiziellen Repository lieferte null Treffer, mit `incomplete_results: false`. [Aufgabe](https://openrsi.foundation/openrsi-physics/#commons/p/PC-257) · [Issue-Suche](https://github.com/OpenRSI-Foundation/physics-commons/issues?q=is%3Aissue+%22PC-257%22)
- Han et al. verwenden für ihren geometrischen Satz eine Primzahldimension. Ihre Berechnungsmethode für Stabilisatorentropien behandelt auch zusammengesetzte Dimensionen. Die Zerlegung in teilerfremde Dimensionen, der topologische Wert für Quantendoppel und die Markow-Konstruktion für ideale Sektoren haben jeweils Vorarbeiten. Die Beweise verorten die hier verwendeten Schritte bei diesen Quellen.

## Herleitung

- Die chinesische Restzerlegung am einzelnen Gitterplatz mit dem geometrischen Satz von Han et al. kombiniert. Entscheidend sind derselbe räumliche Schnitt für alle Faktoren und die Vererbung der Bedingung an lokale Pauli-Operatoren.
- Für Zustände nach einem gegebenen lokalen Schaltkreis zuerst nur die Vergrößerung der Messgebiete betrachtet. Sie liefert eine obere Schranke. Durch Anwendung des inversen Schaltkreises auf zwei kleinere Gebiete entsteht auch die untere Schranke. Die Stützbedingung auf dem konditionierenden Gebiet B wird in beiden Richtungen benötigt.
- Für endliche Gruppen die Referenzwerte separat aus dem Schmidt-Spektrum der Wellenfunktion hergeleitet. Unzusammenhängende Gebiete erfordern eigene Randbedingungen. Die Formel auf Schnitte mit mindestens einer zusammenhängenden Seite beschränkt.
- Eine gruppentheoretische Prüfung für beliebige Stabilisatordimensionen und eine Operatorbedingung für allgemeinere Zustände ergänzt. Für nur annähernd lokal unsichtbare Sektoren den verbleibenden Fehler explizit abgeschätzt.

## Ausgeführte Gegenprüfungen

Im Aufgabenordner mit Python 3.9.6 die folgenden Programme ausgeführt. Alle drei endeten mit Exit-Code 0. Die ungekürzte Standardausgabe ist in [check_output.txt](check_output.txt) festgehalten.

| Befehl | Ergebnis |
|---|---|
| `python3 -I verify_group.py` | Für fünf Quantendoppel die reduzierten Matrizen direkt aus den Kantenkonfigurationen aufgebaut. Für die nichtabelsche Gruppe S₃ hatten die vier Matrizen in der Reihenfolge AB, BC, B, ABC die flachen Ränge 216, 216, 36, 36. Für die zyklische Gruppe der Ordnung 6 stimmten alle vier Spektren mit den Produkten der unabhängig berechneten Spektren der Gruppen der Ordnungen 2 und 3 überein. |
| `python3 -I verify_dressing.py` | Für die beiden Vergleichsschnitte und den zentralen Schnitt vor und nach dem Gatter jeweils exakt exp(I) = 4. Die Randspektren und der identische, strikt positive Entropieverlust zweier Gebiete wurden über ganzzahlige Matrizen und rationale Potenzen geprüft. |
| `python3 -I verify_certificates.py` | Für 6, 10, 15 und 30 die Phasen der zyklischen Pauli-Zerlegung auf jedem Basiszustand geprüft. Der Quotient im separaten Dreiplatz-Beispiel bei Dimension 4 war Z₂ × Z₂. Beim lokal unterscheidbaren Markow-Sektor war I ≈ 0,80162052 kleiner als −ln(19/48) ≈ 0,92676203. |

Beim zweiten Durchlauf in einem leeren temporären Verzeichnis stimmten die Ausgaben aller drei einzeln kopierten Programme mit der gespeicherten Ausgabe überein. Alle lokalen Links in den sechs Markdown-Dokumenten wurden auf vorhandene Zieldateien geprüft. Ein zusätzlicher KI-Gegencheck verglich die Schnittzeichnung und Größenschranke direkt mit Satz 1 und Abbildung 1(b) von Han et al. und kontrollierte die Rückrichtung der Schaltkreisabschätzung.

Die Programme prüfen endliche Instanzen. Für die Aussagen über ganze Modellklassen sind die schriftlichen Beweise maßgeblich. Bei Abschluss dieser Forschungsrunde lagen alle Ergebnisse lokal vor.
