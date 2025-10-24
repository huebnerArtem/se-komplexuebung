# Projektmanagement mit GitHub Issues und Projects

In dieser Aufgabe wird GitHub für Projektmanagement genutzt. Es wird ein minimales Project Board erstellt, eine User Story als Issue überführt, ein Feature bearbeitet und über einen Pull Request gelöst.

## Schritte

### 1. GitHub Project (Board) erstellen
1. Gehe zu deinem GitHub-Repository `se-komplexuebung`.
2. Klicke auf den Tab "Projects".
3. Klicke auf "New project" und wähle "Board" (klassisches Kanban-Board).
4. Gib einen Namen ein, z.B. "Motor Simulation Development".
5. Erstelle die Spalten: "To Do", "In Progress", "Done".
6. Klicke auf "Create project".

### 2. User Story als Issue überführen
1. Gehe zu den User Stories in `aufgaben/01-anforderungen/userstories.md`.
2. Wähle eine User Story aus, z.B. **User Story 1: Simulation starten**.
3. Gehe zum Tab "Issues" in deinem Repository.
4. Klicke auf "New issue".
5. Titel: "Implementiere Simulation starten (User Story 1)"
6. Beschreibung: Kopiere die User Story und Akzeptanzkriterien.
7. Weise Labels zu, z.B. "enhancement", "user-story".
8. Klicke auf "Submit new issue".
9. Gehe zurück zum Project Board und füge das Issue zur "To Do"-Spalte hinzu.

### 3. Feature bearbeiten
1. Erstelle einen neuen Branch für das Feature:
   ```bash
   git checkout -b feature/simulation-starten
   ```
2. Bearbeite das Feature. Zum Beispiel, füge eine Start-Funktion zur `MotorSim`-Klasse hinzu oder verbessere die `run`-Methode.
   - Öffne `aufgaben/03-oop/simp_arch/motorsim.py`.
   - Füge eine `start_simulation()`-Methode hinzu, die die Simulation mit Standardparametern startet.
3. Teste die Änderungen lokal.
4. Committe die Änderungen:
   ```bash
   git add aufgaben/03-oop/simp_arch/motorsim.py
   git commit -m "feat: Implementiere Simulation starten mit Standardparametern"
   ```

### 4. Pull Request erstellen und lösen
1. Pushe den Branch:
   ```bash
   git push origin feature/simulation-starten
   ```
2. Gehe zu GitHub und klicke auf "Compare & pull request" (erscheint automatisch nach dem Push).
3. Titel: "Implementiere Simulation starten (User Story 1)"
4. Beschreibung: Beschreibe die Änderungen und referenziere das Issue (z.B. "Closes #1").
5. Klicke auf "Create pull request".
6. Warte auf CI/CD (GitHub Actions) - die Tests sollten durchlaufen.
7. Merge den Pull Request:
   - Klicke auf "Merge pull request".
   - Lösche den Branch nach dem Merge.
8. Gehe zum Project Board und verschiebe das Issue von "In Progress" nach "Done".

## Beispiel-Implementierung
Füge zur `MotorSim`-Klasse in `motorsim.py` hinzu:

```python
def start_simulation(self, voltage=12.0, duration=10.0):
    """Startet die Simulation mit Standardparametern"""
    print(f"Starte Simulation mit {voltage}V für {duration}s")
    final_speed = self.run(T=duration, dt=0.01)
    print(f"Simulation beendet. Endgeschwindigkeit: {final_speed} rad/s")
    return final_speed
```

## Hinweise
- Issues dienen zur Nachverfolgung von Aufgaben und Diskussionen.
- Projects bieten eine visuelle Übersicht über den Fortschritt.
- Pull Requests ermöglichen Code-Reviews und automatisierte Tests vor dem Merge.
- Bei größeren Projekten können mehrere Issues und Branches parallel bearbeitet werden.