# Übung 03: OOP – Python-Code aus UML-Diagrammen ableiten

## Aufgabe

In dieser Übung leiten Sie aus den UML-Diagrammen der vorherigen Stufe (Use Case, Klassen, Sequenz) Python-Code ab. Sie implementieren die Kernklassen und -methoden für das Gleichstrommotor-Simulationsmodell unter Verwendung objektorientierter Prinzipien (Kapselung, Vererbung, Polymorphismus). Der Code soll die in den Diagrammen spezifizierten Strukturen und Interaktionen widerspiegeln.

Basierend auf den Diagrammen in [`02-modellierung/`](../02-modellierung/) (z.B. `class_diagram.puml`, `sequence_diagram.puml`) erstellen Sie eine modulare Python-Anwendung.

## Ziele

- UML-Diagramme in ausführbaren Code umsetzen.
- Objektorientierte Programmierung (OOP) anwenden.
- Code modular und wiederverwendbar gestalten.
- Grundlagen der Simulation implementieren (z.B. Motor-Modell, Regler).

## Schritte

1. **Klassen identifizieren:** Analysieren Sie das Klassendiagramm und definieren Sie Klassen wie `Motor`, `Sensor`, `Regler`, `Simulator`.
2. **Attribute und Methoden implementieren:** Fügen Sie Attribute (z.B. `spannung`, `geschwindigkeit`) und Methoden (z.B. `start()`, `update()`) hinzu.
3. **Interaktionen umsetzen:** Verwenden Sie das Sequenzdiagramm, um Methodenaufrufe und Datenflüsse zu implementieren.
4. **Vererbung und Polymorphismus:** Nutzen Sie Basisklassen (z.B. `Component`) für gemeinsame Eigenschaften.
5. **Simulation laufen lassen:** Implementieren Sie eine Hauptklasse (z.B. `Simulation`), die die Komponenten integriert und eine einfache Schleife für die Simulation ausführt.
6. **Testen:** Führen Sie den Code aus und überprüfen Sie, ob er die Use Cases erfüllt (z.B. Simulation starten, Parameter ändern).

## Abgabe

- Python-Dateien (z.B. `motor.py`, `simulator.py`) im Ordner `03-oop/`.
- Aktualisierte `README.md` mit einer kurzen Beschreibung der Implementierung und Anweisungen zum Ausführen.
- Optional: Ein einfaches Skript (`main.py`), das die Simulation demonstriert.

## Bewertungskriterien

- Korrekte Umsetzung der Diagramme (Klassenstruktur, Methoden).
- Anwendung von OOP-Prinzipien (z.B. keine globalen Variablen).
- Funktionalität: Code läuft ohne Fehler und simuliert grundlegende Verhaltensweisen.
- Lesbarkeit und Kommentierung des Codes.
- Abdeckung der Use Cases aus Stufe 01.

Viel Erfolg!