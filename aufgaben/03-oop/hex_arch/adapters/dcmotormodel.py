from core.ports import PlantModelPort
import numpy as np

class DCMotorModel(PlantModelPort):
    def __init__(self, R, L, J, km, kr):
        self.A = np.array([[-kr/J, km/J],
                           [-km/L, -R/L]])
        self.B = np.array([[0],
                           [1/L]])

    def f(self, x: np.ndarray, u: np.ndarray) -> np.ndarray:
        x = x.reshape(-1, 1)  # Ensure x is a column vector
        u = u.reshape(-1, 1)  # Ensure u is a column vector
        dx = self.A @ x + self.B @ u
        return dx