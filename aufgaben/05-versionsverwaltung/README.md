# Versionsverwaltung mit Git

In dieser Aufgabe wird das Repository `se-komplexuebung` mit Git versioniert. Falls das Repository bereits geklont wurde, muss das alte entfernt und ein neues Git-Repository erstellt werden. Anschließend wird ein Feature-Branch erstellt, eine kleine Änderung vorgenommen und dieser Branch in den `main`-Branch gemergt.

## Schritte

### 1. Altes Git-Repository entfernen (falls vorhanden)
Falls das `se-komplexuebung`-Verzeichnis bereits ein Git-Repository ist (z.B. durch vorheriges Klonen), entferne nur das Git-Repository:

```bash
cd <pfadzu>/se-komplexuebung
rm -rf .git
```

### 2. Neues Git-Repository initialisieren
Initialisiere ein neues Git-Repository im bestehenden Verzeichnis:

```bash
cd <pfadzu>/se-komplexuebung
git init
```

### 3. Dateien hinzufügen und ersten Commit machen
Füge alle vorhandenen Dateien hinzu und mache den ersten Commit:

```bash
git add .
git commit -m "Initial commit: Software Engineering Komplexübung"
```

### 4. Feature-Branch erstellen
Erstelle einen neuen Branch für eine kleine Änderung (für Übungszwecke eine einfache Textdatei ändern):

```bash
git checkout -b feature/dummy
```

### 5. Kleine Änderung vornehmen
Nehme eine kleine Änderung vor:

```bash
# Beispiel: Ändere einer Datei
echo "Hallo Git!" >> aufgaben/05-versionsverwaltung/dummyfeature.txt
```

Füge die Änderung hinzu und committe sie:

```bash
git add aufgaben/05-versionsverwaltung/dummyfeature.txt
git commit -m "feat: Änderung Datei dummyfeature.txt"
```

### 6. Branch mergen
Wechsle zurück zum `main`-Branch und merge den Feature-Branch:

```bash
git checkout main
git merge feature/dummy
```

### 7. Branch löschen (optional)
Nach dem erfolgreichen Merge kann der Feature-Branch gelöscht werden:

```bash
git branch -d feature/dummy
```

## Überprüfung
Überprüfe den Git-Status und die Historie:

```bash
git log --oneline
git status
```

Das Repository sollte nun versioniert sein mit mindestens zwei Commits: dem Initial-Commit und dem Merge-Commit.