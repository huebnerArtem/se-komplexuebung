import numpy as np
from core.ports import PlantModelPort, PlantControllerPort, PlantDataSinkPort

class Simulator:
    def __init__(self,  plant_model: PlantModelPort, 
                        plant_controller: PlantControllerPort,
                        data_sink: PlantDataSinkPort):
        
        self.plant_model = plant_model
        self.plant_controller = plant_controller
        self.data_sink = data_sink

    def run(self, t_end, dt):
        t = np.arange(0, t_end + dt, dt)
        x = np.zeros((2,len(t))) # Initial state
        for k in range(len(t)-1):
            u = self.plant_controller.run_ctrl(np.array([1.0]), x[0, k])
            dx = self.plant_model.f(x[:, k], u).reshape(-1)
            x[:, k+1] = x[:, k] + dx * dt

        self.data_sink.write_data(x)

        return x
    