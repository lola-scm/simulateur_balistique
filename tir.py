class Tir:
    def __init__(self, angle, vitesse, portee, hauteur, duree, points=None):
        self.angle = angle
        self.vitesse = vitesse
        self.portee = portee
        self.hauteur = hauteur
        self.duree = duree
        self.points = points if points is not None else []

    def afficher(self):
        print("-" * 40)
        print(f"  Angle        : {self.angle}°")
        print(f"  Vitesse      : {self.vitesse} m/s")
        print(f"  Portée       : {self.portee:.2f} m")
        print(f"  Hauteur max  : {self.hauteur:.2f} m")
        print(f"  Durée        : {self.duree:.2f} s")
        print("-" * 40)

    def vers_dict(self):
        return {
            "angle": self.angle,
            "vitesse": self.vitesse,
            "portee": round(self.portee, 2),
            "hauteur": round(self.hauteur, 2),
            "duree": round(self.duree, 2),
        }
