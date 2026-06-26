import math
from tir import Tir

DENSITE_AIR = 1.225

class Simulation:
    def __init__(self, gravite=9.81, pas=0.01, avec_air=False):
        self.gravite = gravite
        self.pas = pas
        self.avec_air = avec_air

    def calculer(self, angle, vitesse, projectile=None):
        rad = math.radians(angle)
        vx = vitesse * math.cos(rad)
        vy = vitesse * math.sin(rad)
        x, y = 0.0, 0.0
        points = [(0.0, 0.0)]
        hauteur_max = 0.0
        duree = 0.0
        compteur = 0

        while True:
            duree += self.pas
            compteur += 1
            fx, fy = 0.0, 0.0

            if self.avec_air and projectile:
                v = math.sqrt(vx**2 + vy**2)
                if v > 0:
                    trainee = 0.5 * projectile.cx * DENSITE_AIR * projectile.surface() * v**2
                    fx = -(trainee / projectile.masse) * (vx / v)
                    fy = -(trainee / projectile.masse) * (vy / v)

            vx += fx * self.pas
            vy += (fy - self.gravite) * self.pas
            x += vx * self.pas
            y += vy * self.pas

            if y < 0:
                points.append((round(x, 2), 0.0))
                break

            if compteur % 5 == 0:
                points.append((round(x, 2), round(y, 2)))

            if y > hauteur_max:
                hauteur_max = y

        return Tir(angle, vitesse, round(x, 2), round(hauteur_max, 2), round(duree, 2), points)
