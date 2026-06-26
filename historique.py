import csv
import json
import os
from tir import Tir

class Historique:
    def __init__(self, fichier="historique.json"):
        self.liste = []
        self.fichier = fichier

    def ajouter(self, tir):
        self.liste.append(tir)
        print(f"[Historique] {len(self.liste)} tir(s) enregistré(s).")

    def sauvegarder(self):
        if self.fichier.endswith(".csv"):
            with open(self.fichier, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=["angle", "vitesse", "portee", "hauteur", "duree"])
                writer.writeheader()
                for tir in self.liste:
                    writer.writerow(tir.vers_dict())
        else:
            with open(self.fichier, "w", encoding="utf-8") as f:
                json.dump([tir.vers_dict() for tir in self.liste], f, indent=4)
        print(f"[Historique] Sauvegardé : {self.fichier}")

    def charger(self):
        if not os.path.exists(self.fichier):
            print(f"[Historique] Fichier introuvable.")
            return
        if self.fichier.endswith(".csv"):
            with open(self.fichier, "r", encoding="utf-8") as f:
                for ligne in csv.DictReader(f):
                    self.liste.append(Tir(float(ligne["angle"]), float(ligne["vitesse"]),
                        float(ligne["portee"]), float(ligne["hauteur"]), float(ligne["duree"])))
        else:
            with open(self.fichier, "r", encoding="utf-8") as f:
                for d in json.load(f):
                    self.liste.append(Tir(d["angle"], d["vitesse"], d["portee"], d["hauteur"], d["duree"]))
        print(f"[Historique] {len(self.liste)} tir(s) chargé(s).")

    def meilleurs(self, n=3):
        return sorted(self.liste, key=lambda t: t.portee, reverse=True)[:n]

    def afficher_classement(self):
        print("\n=== Meilleurs tirs (portée) ===")
        for i, tir in enumerate(self.meilleurs(), start=1):
            print(f"  {i}. {tir.portee} m — {tir.angle}° à {tir.vitesse} m/s")
