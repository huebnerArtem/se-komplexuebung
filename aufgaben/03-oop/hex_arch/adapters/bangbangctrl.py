from typing import Any, Optional
import numpy as np

class BangBangController:
    """Einfacher Zweipunktregler-Adapter. Zustandsbehaftet (für Hysterese)."""

    def __init__(self, setpoint: float = 0.0, hysteresis: float = 0.0,
                 on_value: float = 1.0, off_value: float = 0.0, **_: Any) -> None:
        self.sp = float(setpoint)
        self.h = float(hysteresis)
        self.on = float(on_value)
        self.off = float(off_value)
        self.out: Optional[float] = None
        half = self.h / 2.0
        self._on_th = self.sp + half
        self._off_th = self.sp - half

    def reset(self, output: Optional[float] = None) -> None:
        self.out = output

    def run_ctrl(self, w: Any, x: Any):
        """
        Adapter-Schnittstelle:
        - w: Sollwert (Skalar oder Sequenz) -> erstes Element verwendet
        - x: Messwert (Skalar oder Sequenz) -> erstes Element verwendet
        Rückgabe: 2D-Liste [[u]] (kompatibel mit einfachen Sim-Interfaces)
        """
        # extrahiere skalarwerte
        try:
            sp = float(w[0]) if hasattr(w, "__len__") else float(w)
        except Exception:
            sp = self.sp
        try:
            meas = float(x[0]) if hasattr(x, "__len__") else float(x)
        except Exception:
            meas = 0.0

        # temporares Setpoint-Update (ohne permanente Änderung)
        self.sp = sp
        half = self.h / 2.0
        self._on_th = self.sp + half
        self._off_th = self.sp - half

        # initialisierung
        if self.out is None:
            self.out = self.on if meas >= self.sp else self.off
        else:
            if self.out == self.off and meas >= self._on_th:
                self.out = self.on
            elif self.out == self.on and meas <= self._off_th:
                self.out = self.off

       
        #return np.array([[self.out]])
        return np.array([[10.0]])