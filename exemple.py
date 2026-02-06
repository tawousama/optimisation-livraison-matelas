
"""
Exemple d'utilisation des modèles pour la livraison de matelas
"""
from models import Matelas, Camion, ChargementMatelas, ChargementCamion, Livraison


def exemple_simple():
    """
    Exemple simple avec quelques matelas et un camion
    """
    print("=" * 70)
    print("EXEMPLE SIMPLE D'UTILISATION DES MODÈLES")
    print("=" * 70)
    
    # Création des matelas à livrer
    matelas_simple = Matelas(
        id="MAT001",
        nom="Matelas Simple 90x190",
        longueur=190,
        largeur=90,
        epaisseur=25,
        poids=20,
        quantite=10
    )
    
    matelas_double = Matelas(
        id="MAT002",
        nom="Matelas Double 140x190",
        longueur=190,
        largeur=140,
        epaisseur=25,
        poids=30,
        quantite=8
    )
    
    matelas_queen = Matelas(
        id="MAT003",
        nom="Matelas Queen 160x200",
        longueur=200,
        largeur=160,
        epaisseur=30,
        poids=40,
        quantite=5
    )
    
    print("\nMatelas à livrer :")
    print(f"  {matelas_simple}")
    print(f"  {matelas_double}")
    print(f"  {matelas_queen}")
    
    # Création du camion
    camion = Camion(
        id="CAM001",
        nom="Camion 20m³",
        longueur=600,
        largeur=240,
        hauteur=240,
        charge_max=2000
    )
    
    print(f"\nCamion disponible :")
    print(f"  {camion}")
    
    # Simulation d'un chargement (exemple manuel)
    chargement1 = ChargementMatelas(matelas=matelas_simple, quantite_chargee=6)
    chargement2 = ChargementMatelas(matelas=matelas_double, quantite_chargee=4)
    chargement3 = ChargementMatelas(matelas=matelas_queen, quantite_chargee=2)
    
    chargement_camion = ChargementCamion(
        camion=camion,
        chargements=[chargement1, chargement2, chargement3]
    )
    
    print(f"\nChargement du camion :")
    print(f"  Poids total : {chargement_camion.poids_total} kg / {camion.charge_max} kg")
    print(f"  Taux de remplissage poids : {chargement_camion.taux_remplissage_poids:.1f}%")
    print(f"  Taux de remplissage volume : {chargement_camion.taux_remplissage_volume:.1f}%")
    print(f"  Chargement valide : {'✓ OUI' if chargement_camion.est_valide() else '✗ NON'}")
    
    # Création de la livraison
    livraison = Livraison(
        matelas_a_livrer=[matelas_simple, matelas_double, matelas_queen],
        camions_disponibles=[camion],
        chargements_camions=[chargement_camion]
    )
    
    print("\n")
    print(livraison.afficher_resume())


def exemple_multi_camions():
    """
    Exemple avec plusieurs camions nécessaires
    """
    print("\n\n" + "=" * 70)
    print("EXEMPLE AVEC PLUSIEURS CAMIONS")
    print("=" * 70)
    
    # Matelas à livrer
    matelas_types = [
        Matelas("MAT001", "Simple 90x190", 190, 90, 25, 20, 15),
        Matelas("MAT002", "Double 140x190", 190, 140, 25, 30, 12),
        Matelas("MAT003", "Queen 160x200", 200, 160, 30, 40, 10),
    ]
    
    # Camion disponible (on va en utiliser plusieurs du même type)
    camion_type = Camion("CAM001", "Camion Standard", 600, 240, 240, 1500)
    
    # Simulation : Camion 1
    camion1_chargements = [
        ChargementMatelas(matelas_types[0], 8),
        ChargementMatelas(matelas_types[1], 6),
    ]
    chargement_camion1 = ChargementCamion(camion_type, camion1_chargements)
    
    # Simulation : Camion 2
    camion2_chargements = [
        ChargementMatelas(matelas_types[0], 7),
        ChargementMatelas(matelas_types[1], 6),
        ChargementMatelas(matelas_types[2], 5),
    ]
    chargement_camion2 = ChargementCamion(camion_type, camion2_chargements)
    
    # Simulation : Camion 3
    camion3_chargements = [
        ChargementMatelas(matelas_types[2], 5),
    ]
    chargement_camion3 = ChargementCamion(camion_type, camion3_chargements)
    
    # Création de la livraison
    livraison = Livraison(
        matelas_a_livrer=matelas_types,
        camions_disponibles=[camion_type],
        chargements_camions=[chargement_camion1, chargement_camion2, chargement_camion3]
    )
    
    print(livraison.afficher_resume())


if __name__ == "__main__":
    exemple_simple()
    exemple_multi_camions()