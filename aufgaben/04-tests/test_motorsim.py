import numpy as np
import sys
import os

# Pfad zu simp_arch hinzufügen
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '03-oop', 'simp_arch'))

from motorsim import MotorSim

def test_step_dimensions():
    """Testfunktion für MotorSim.step() - prüft korrekte Dimensionen"""
    
    # Test 1: Korrekte Dimension mit 1D-Array
    sim = MotorSim(R=1.0, L=0.5, J=0.01, km=0.1, kr=0.01)
    u_1d = np.array([12.0])
    try:
        sim.step(u_1d, dt=0.01)
        print("✓ Test 1 (1D-Array): Erfolgreich - korrekte Dimension akzeptiert")
    except Exception as e:
        print(f"✗ Test 1 (1D-Array): Fehlgeschlagen - {e}")
    
    # Test 2: Korrekte Dimension mit 2D-Array
    sim = MotorSim(R=1.0, L=0.5, J=0.01, km=0.1, kr=0.01)
    u_2d = np.array([[12.0]])
    try:
        sim.step(u_2d, dt=0.01)
        print("✓ Test 2 (2D-Array): Erfolgreich - korrekte Dimension akzeptiert")
    except Exception as e:
        print(f"✗ Test 2 (2D-Array): Fehlgeschlagen - {e}")
    
    # Test 3: Falsche Dimension (mehr Elemente)
    sim = MotorSim(R=1.0, L=0.5, J=0.01, km=0.1, kr=0.01)
    u_wrong = np.array([12.0, 5.0])  # Zu viele Elemente
    try:
        sim.step(u_wrong, dt=0.01)
        print("✗ Test 3 (falsche Dimension): Erfolgreich (unerwartet) - sollte fehlschlagen")
    except Exception as e:
        print(f"✓ Test 3 (falsche Dimension): Erfolgreich - Fehler wie erwartet: {e}")

if __name__ == "__main__":
    test_step_dimensions()