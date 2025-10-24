# User Stories für das Simulationsmodell: Gleichstrommotor-Simulation (aus Nutzersicht)

## User Story 1: Simulation starten
Als Student möchte ich die Simulation des Gleichstrommotors einfach starten, um das Verhalten des Motors zu beobachten, damit ich die theoretischen Grundlagen besser verstehe.

**Akzeptanzkriterien:**
- Die Simulation startet mit einem Tastendruck.
- Standardparameter (z.B. Spannung 12V, Last 0) sind voreingestellt.
- Eine Bestätigungsnachricht erscheint, wenn die Simulation läuft.


## User Story 2: Parameter anpassen
Als Entwickler möchte ich ein Modul zur parametrierten Batch-Ausführung, damit viele Simulationen reproduzierbar laufen.

**Akzeptanzkriterien:**
Akzeptanzkriterien / Tasks:
- Modul: batch_runner.run(param_grid, max_workers=4, result_dir).
- Parametrierung als JSON/CSV (Schema dokumentiert).
- Ergebnisse pro Lauf: result_{id}.json + data_{id}.csv.
- Unterstützung für Abbruch / Pause via CancellationToken.
- Optional: parallele Ausführung (ThreadPool/ProcessPool) mit Ressourcenlimit.
- Integrationstest: kleiner Sweep (3x3) erzeugt korrekte Dateien.

## User Story 3: ...

## User Story 4: ...



## User Story 5: ...


