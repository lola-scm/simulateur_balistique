import matplotlib.pyplot as plt
from canon import Canon
from projectile import Projectile
from simulation import Simulation
from historique import Historique

def saisir_nombre(message, mini=None, maxi=None):
    while True:
        try:
            valeur = float(input(message))
            if mini is not None and valeur < mini:
                print(f"  Minimum : {mini}")
                continue
            if maxi is not None and valeur > maxi:
                print(f"  Maximum : {maxi}")
                continue
            return valeur
        except ValueError:
            print("  Entrez un nombre valide.")

def afficher_graphique(tirs):
    plt.figure(figsize=(10, 5))
    plt.title("Trajectoires balistiques")
    plt.xlabel("Distance (m)")
    plt.ylabel("Hauteur (m)")
    plt.grid(True)
    for label, tir in tirs:
        if tir.points:
            xs = [p[0] for p in tir.points]
            ys = [p[1] for p in tir.points]
            plt.plot(xs, ys, label=label)
    plt.legend()
    plt.tight_layout()
    plt.show()

def tir_simple(historique):
    print("\n--- Tir simple ---")
    angle = saisir_nombre("  Angle (1° à 89°) : ", 1, 89)
    vitesse = saisir_nombre("  Vitesse (m/s) : ", 1, 2000)
    avec_air = input("  Résistance de l'air ? (o/n) : ").strip().lower() == "o"

    canon = Canon(angle=angle, vitesse=vitesse, simulation=Simulation(avec_air=avec_air))
    tir = canon.tirer()
    tir.afficher()
    historique.ajouter(tir)

    if input("  Afficher la trajectoire ? (o/n) : ").strip().lower() == "o":
        afficher_graphique([(f"{angle}° / {vitesse} m/s", tir)])

def comparer_tirs(historique):
    print("\n--- Comparaison de tirs ---")
    nb = int(saisir_nombre("  Nombre de tirs (2 à 5) : ", 2, 5))
    tirs = []
    for i in range(nb):
        print(f"\n  Tir {i + 1} :")
        angle = saisir_nombre("    Angle : ", 1, 89)
        vitesse = saisir_nombre("    Vitesse : ", 1, 2000)
        canon = Canon(angle=angle, vitesse=vitesse)
        tir = canon.tirer()
        tir.afficher()
        historique.ajouter(tir)
        tirs.append((f"Tir {i+1} : {angle}°", tir))
    afficher_graphique(tirs)

def voir_historique(historique):
    if not historique.liste:
        print("\n  Aucun tir enregistré.")
        return
    historique.afficher_classement()
    if input("  Sauvegarder ? (o/n) : ").strip().lower() == "o":
        fmt = input("  Format (json/csv) : ").strip().lower()
        historique.fichier = "historique.csv" if fmt == "csv" else "historique.json"
        historique.sauvegarder()

def main():
    print("=" * 40)
    print("   SIMULATEUR BALISTIQUE")
    print("=" * 40)
    historique = Historique()

    while True:
        print("\n  1. Tir simple")
        print("  2. Comparer des tirs")
        print("  3. Historique")
        print("  4. Quitter")
        choix = input("\nChoix : ").strip()

        if choix == "1":
            tir_simple(historique)
        elif choix == "2":
            comparer_tirs(historique)
        elif choix == "3":
            voir_historique(historique)
        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("  Choix invalide.")

if __name__ == "__main__":
    main()
