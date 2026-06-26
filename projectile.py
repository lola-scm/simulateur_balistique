import math

class Projectile:
    def __init__(self, masse=1.0, diametre=0.05, cx=0.47):
        self.masse = masse
        self.diametre = diametre
        self.cx = cx

    def surface(self):
        return math.pi * (self.diametre / 2) ** 2
