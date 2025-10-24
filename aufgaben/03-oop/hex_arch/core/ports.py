from abc import ABC, abstractmethod
import numpy as np


class PlantModelPort(ABC):
    @abstractmethod
    def f(self, x: np.ndarray, u: np.ndarray) -> np.ndarray:
        ...

class PlantControllerPort(ABC):
    @abstractmethod
    def run_ctrl(self, w: np.ndarray, x: np.ndarray) -> np.ndarray:
        ...

class PlantDataSinkPort(ABC):
    @abstractmethod
    def write_data(self, x: np.ndarray):
        ...