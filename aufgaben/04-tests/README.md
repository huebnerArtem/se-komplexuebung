In dieser Aufgabe soll eine Testfunktion geschrieben werden, die die Datei `03-oop/simp_arch/motorsim.py` testet. Speziell soll die `step`-Methode auf korrekte Dimensionen geprüft werden.

## Aufgabe: Test für MotorSim.step()

Schreibe eine einfache Testfunktion, die folgende Aspekte prüft:
- Die `step`-Methode akzeptiert Eingaben mit korrekten Dimensionen (z.B. `u` als 1D- oder 2D-Array mit Form (1,) oder (1,1)).
- Bei falschen Dimensionen (z.B. `u` mit mehr als einem Element) wird ein Fehler geworfen oder die Berechnung schlägt fehl.

### Beispiel-Testfunktion

```python
import numpy as np
from simp_arch.motorsim import MotorSim

def test_step_dimensions():
    # Erstelle eine MotorSim-Instanz
    sim = MotorSim(R=1.0, L=0.5, J=0.01, km=0.1, kr=0.01)
    
    # Test mit korrekter Dimension: u als 1D-Array
    u_correct_1d = np.array([12.0])
    try:
        sim.step(u_correct_1d, dt=0.01)
        print("Test 1 (1D-Array): Erfolgreich")
    except Exception as e:
        print(f"Test 1 (1D-Array): Fehlgeschlagen - {e}")
    
    # Test mit korrekter Dimension: u als 2D-Array
    sim = MotorSim(R=1.0, L=0.5, J=0.01, km=0.1, kr=0.01)  # Reset
    u_correct_2d = np.array([[12.0]])
    try:
        sim.step(u_correct_2d, dt=0.01)
        print("Test 2 (2D-Array): Erfolgreich")
    except Exception as e:
        print(f"Test 2 (2D-Array): Fehlgeschlagen - {e}")
    
    # Test mit falscher Dimension: u mit mehr Elementen
    sim = MotorSim(R=1.0, L=0.5, J=0.01, km=0.1, kr=0.01)  # Reset
    u_wrong = np.array([12.0, 5.0])  # Falsche Dimension
    try:
        sim.step(u_wrong, dt=0.01)
        print("Test 3 (falsche Dimension): Erfolgreich (unerwartet)")
    except Exception as e:
        print(f"Test 3 (falsche Dimension): Erfolgreich - Fehler wie erwartet: {e}")

if __name__ == "__main__":
    test_step_dimensions()
```

Führe diesen Test aus, um zu überprüfen, ob die `step`-Methode korrekt mit Dimensionen umgeht.