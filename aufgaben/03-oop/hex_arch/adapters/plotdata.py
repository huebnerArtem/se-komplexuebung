from core.ports import PlantDataSinkPort
import numpy as np
import matplotlib.pyplot as plt

class DataPlotter(PlantDataSinkPort):
    def write_data(self, x: np.ndarray):
        plt.figure()
        plt.plot(x[0,:], label='omega')
        plt.plot(x[1,:], label='i')
        plt.legend()
        plt.show()

