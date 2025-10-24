import numpy as np
import sys
import os
import pytest

# Pfad zu simp_arch hinzufügen
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '03-oop', 'simp_arch'))

from motorsim import MotorSim

def test_step_correct_dimensions_1d():
    """Test mit korrekter 1D-Dimension"""
    sim = MotorSim(R=1.0, L=0.5, J=0.01, km=0.1, kr=0.01)
    u = np.array([12.0])
    # Sollte keine Exception werfen
    sim.step(u, dt=0.01)

def test_step_correct_dimensions_2d():
    """Test mit korrekter 2D-Dimension"""
    sim = MotorSim(R=1.0, L=0.5, J=0.01, km=0.1, kr=0.01)
    u = np.array([[12.0]])
    # Sollte keine Exception werfen
    sim.step(u, dt=0.01)

def test_step_wrong_dimensions():
    """Test mit falscher Dimension - sollte fehlschlagen"""
    sim = MotorSim(R=1.0, L=0.5, J=0.01, km=0.1, kr=0.01)
    u_wrong = np.array([12.0, 5.0])  # Zu viele Elemente
    # Sollte eine Exception werfen (z.B. ValueError oder ähnlich)
    with pytest.raises((ValueError, Exception)):
        sim.step(u_wrong, dt=0.01)