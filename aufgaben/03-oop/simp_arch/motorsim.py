import numpy as np
import matplotlib.pyplot as plt

class MotorSim:

    def __init__(self, R, L, J, km, kr):

        self.A = np.array([[-kr / J, km / J],
                           [-km / L, -R / L]])
        self.B = np.array([[0],[1 / L]])
        self.x = np.array([[0.],[0.]])  

    def step(self, u, dt):
        dxdt = self.A @ self.x + self.B @ u
        self.x += dxdt * dt

    def run(self, T, dt):
        self.logger = []
        num_steps = int(T / dt)
        for _ in range(num_steps):
            u = np.array([[12.0]])
            self.step(u, dt)
            self.logger.append(self.x.copy())

        plt.plot([state[:,0] for state in self.logger])
        plt.xlabel("Time (s)")
        plt.ylabel("Speed (rad/s)")
        plt.title("Motor Speed Over Time")
        plt.grid()
        plt.show()
        return self.x[0,0]

if __name__ == "__main__":
    sim = MotorSim(R=1.0, L=0.5, J=0.01, km=0.1, kr=0.01)
    final_speed = sim.run(T=10.0, dt=0.01)
    print(f"Final speed after 10s: {final_speed} rad/s")
    #print(sim.logger)