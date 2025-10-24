# Automatisierung mit GitHub Actions

In dieser Aufgabe wird ein GitHub-Repository für das `se-komplexuebung`-Projekt angelegt, der Code dorthin gepusht und ein minimales GitHub Actions Workflow für pytest-Tests erstellt.

## Schritte

### 1. GitHub-Repository anlegen
1. Gehe zu [GitHub.com](https://github.com) und melde dich an.
2. Klicke auf "New repository".
3. Gib einen Namen ein, z.B. `se-komplexuebung`.
4. Wähle "Public" oder "Private" (empfohlen: Private für Übungen).
5. **Wichtig:** Füge keine README, .gitignore oder Lizenz hinzu, da das lokale Repository bereits Inhalte hat.
6. Klicke auf "Create repository".

### 2. Lokales Repository mit GitHub verbinden und pushen
Nachdem das GitHub-Repository erstellt wurde, verbinde es mit dem lokalen Repository:

```bash
cd <pfad>/se-komplexuebung

# Remote hinzufügen (ersetze <username> mit deinem GitHub-Benutzernamen)
git remote add origin https://github.com/<username>/se-komplexuebung.git

# Push des main-Branches
git push -u origin main
```

### 3. GitHub Actions Workflow für pytest erstellen
Erstelle die Verzeichnisstruktur für GitHub Actions:

```bash
mkdir -p .github/workflows
```

Erstelle die Workflow-Datei `.github/workflows/pytest.yml` mit folgendem Inhalt:

```yaml
name: Pytest

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v4
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install pytest numpy matplotlib
    - name: Run tests
      run: |
        cd aufgaben/04-tests
        python -m pytest test_motorsim_pytest.py -v
```

### 4. Workflow committen und pushen
Füge die neue Workflow-Datei hinzu, committe und pushe sie:

```bash
git add .github/workflows/pytest.yml
git commit -m "feat: GitHub Actions Workflow für pytest hinzufügen"
git push
```

### 5. Überprüfung
- Gehe zu deinem GitHub-Repository.
- Klicke auf den Tab "Actions".
- Du solltest den Workflow-Lauf sehen, der automatisch gestartet wird.
- Bei jedem Push oder Pull Request werden die Tests automatisch ausgeführt.

## Hinweise
- Der Workflow läuft auf Ubuntu mit Python 3.9.
- Es werden nur die pytest-Tests in `aufgaben/04-tests/test_motorsim_pytest.py` ausgeführt.
- Bei Bedarf können weitere Abhängigkeiten in der `Install dependencies`-Schritt hinzugefügt werden.