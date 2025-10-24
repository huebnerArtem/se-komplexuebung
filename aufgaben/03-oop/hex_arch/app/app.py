from core.simulator import Simulator
from adapters.dcmotormodel import DCMotorModel
from adapters.pidcontroller import PIDController
from adapters.plotdata import DataPlotter
from adapters.bangbangctrl import BangBangController

if __name__ == "__main__":
    motor = DCMotorModel(R=1.0, L=0.5, J=0.01, km=0.1, kr=0.01)
    #controller = PIDController(kp=1.0, ki=0.01, kd=0.0)
    controller = BangBangController(setpoint=50.0, hysteresis=2.0, on_value=1.0, off_value=0.0)
    data_sink = DataPlotter()
    sim   = Simulator(plant_model=motor, plant_controller=controller, data_sink=data_sink)
    y = sim.run(t_end=5.0, dt=0.01)
    print(y)

