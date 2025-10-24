from core.ports import PlantControllerPort
import numpy as np  

class PIDController(PlantControllerPort):
    def __init__(self, kp: float, ki: float, kd: float):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral = 0.0
        self.prev_error = 0.0

    def run_ctrl(self, w: np.ndarray, x: np.ndarray) -> np.ndarray:
        error = w - x
        self.integral += error
        derivative = error - self.prev_error
        self.prev_error = error

        u = (self.kp * error) + (self.ki * self.integral) + (self.kd * derivative)

        return u.reshape(-1, 1)  # Ensure u is a column vector