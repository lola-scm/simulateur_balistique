from simulation import Simulation
from projectile import Projectile

class Canon:
    def __init__(self, nom="Canon", angle=45.0, vitesse=100.0, projectile=None, simulation=None):
        self.nom = nom
        self.angle = angle
        self.vitesse = vitesse
        self.projectile = projectile if projectile is not None else Projectile()
        self.simulation = simulation if simulation is not None else Simulation()

    def tirer(self):
        print(f"\n[{self.nom}] Tir — angle={self.angle}°, vitesse={self.vitesse} m/s")
        return self.simulation.calculer(self.angle, self.vitesse, self.projectile)
