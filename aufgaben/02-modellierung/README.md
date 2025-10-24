# Übung 02: Modellierung – UML-Diagramme mit PlantUML

## Aufgabe

In dieser Übung leiten Sie aus den User Stories und Use Cases der vorherigen Stufe UML-Diagramme ab. Sie erstellen Use Case Diagramme, Paket- bzw. Klassendiagramme und Sequenzdiagramme, um die Anforderungen visuell zu modellieren. Verwenden Sie PlantUML für die Erstellung der Diagramme.


## Ziele

- UML-Diagramme aus textlichen Anforderungen ableiten.
- Verständnis für verschiedene Diagrammtypen entwickeln.
- PlantUML als Tool für diagrammatische Modellierung anwenden.
- Modelle validieren, ob sie die Use Cases abdecken.

## Schritte

1. **Use Case Diagramme erstellen:**
   - Identifizieren Sie Akteure (z.B. Student, Ingenieur) und Use Cases (z.B. Simulation starten).
   - Zeigen Sie Beziehungen zwischen Akteuren und Use Cases.
   - Verwenden Sie Include/Extend für Abhängigkeiten.

2. ***Architektur modellieren:**
   - Entwerfen Sie eine geeignete Architektur für das System (vgl. Architekturmuster)
   - Definieren Sie mögliche Klassen 
   - Visualisieren Sie die Architektur mit einem Paketdiagram (mit Klassen und Ggf. Schnittstellen) 

2. **Klassendiagramm erstellen:**
   - Leiten Sie Klassen aus den Use Cases ab (z.B. Motor, Sensor, Regler).
   - Definieren Sie Attribute, Methoden und Assoziationen.
   - Berücksichtigen Sie Vererbung und Aggregation.
   - Speichern als `class_diagram.puml`.

3. **Sequenzdiagramm erstellen:**
   - Wählen Sie einen Use Case (z.B. Simulation starten) und modellieren Sie den Interaktionsfluss.
   - Zeigen Sie Objekte, Nachrichten und Zeitablauf.
   - Erstellen Sie mindestens 2-3 Sequenzdiagramme für verschiedene Szenarien.
   - Speichern als `sequence_diagram_1.puml`, etc.

4. **Validierung:**
   - Überprüfen Sie mit einer Traceability Matrix, ob alle Use Cases abgedeckt sind.
   - Rendern Sie die Diagramme mit PlantUML und korrigieren Sie Syntaxfehler.

## Abgabe

- PlantUML-Dateien (.puml) im Ordner `models/`.
- Gerenderte Bilder (PNG) im Ordner `render/`.
- Aktualisierte README.md mit Erklärungen zu den Diagrammen.
- Kurze Reflexion: Welche Herausforderungen gab es? (in der README.md).

## Bewertungskriterien

- Korrektheit: Diagramme entsprechen den Use Cases/User Stories.
- Vollständigkeit: Alle wichtigen Elemente modelliert.
- Syntax: Korrekte PlantUML-Syntax.
- Kreativität: Innovative Modellierungslösungen.

## Ressourcen

- PlantUML-Dokumentation: https://plantuml.com/
- Beispiele im PlantUML-Examples-Repo.
- Use Cases und User Stories aus Stufe 01.

Viel Erfolg!