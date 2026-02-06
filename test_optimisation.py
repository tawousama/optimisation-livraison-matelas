"""
Test de l'optimisation de livraison de matelas
"""
from models import Matelas, Camion
from optimiseur import OptimiseurLivraison


def test_optimisation_simple():
    """
    Test avec un cas simple
    """
    print("=" * 70)
    print("TEST D'OPTIMISATION - CAS SIMPLE")
    print("=" * 70)
    print()
    
    # Définition des matelas
    matelas_liste = [
        Matelas(
            id="MAT001",
            nom="Matelas Simple 90x190",
            longueur=190,
            largeur=90,
            epaisseur=25,
            poids=20,
            quantite=15
        ),
        Matelas(
            id="MAT002",
            nom="Matelas Double 140x190",
            longueur=190,
            largeur=140,
            epaisseur=25,
            poids=30,
            quantite=12
        ),
        Matelas(
            id="MAT003",
            nom="Matelas Queen 160x200",
            longueur=200,
            largeur=160,
            epaisseur=30,
            poids=40,
            quantite=10
        ),
    ]
    
    # Définition du camion
    camion = Camion(
        id="CAM001",
        nom="Camion Standard 20m³",
        longueur=600,
        largeur=240,
        hauteur=240,
        charge_max=1500
    )
    
    print("MATELAS À LIVRER:")
    print("-" * 70)
    for m in matelas_liste:
        print(f"  • {m.nom}: {m.quantite} unités, {m.poids} kg/unité")
    
    poids_total = sum(m.poids * m.quantite for m in matelas_liste)
    print(f"\nPoids total à livrer: {poids_total} kg")
    print(f"Capacité du camion: {camion.charge_max} kg")
    print(f"Nombre minimum théorique de camions: {poids_total / camion.charge_max:.1f}")
    print()
    
    # Créer l'optimiseur
    optimiseur = OptimiseurLivraison(matelas_liste, camion)
    
    # Comparer toutes les méthodes
    resultats = optimiseur.comparer_methodes()
    optimiseur.afficher_comparaison(resultats)
    
    # Afficher le détail de la meilleure solution
    meilleure = min(resultats.items(), key=lambda x: x[1].nombre_camions_utilises)
    print("\nDÉTAIL DE LA MEILLEURE SOLUTION:")
    print(meilleure[1].afficher_resume())


def test_optimisation_complexe():
    """
    Test avec un cas plus complexe
    """
    print("\n\n" + "=" * 70)
    print("TEST D'OPTIMISATION - CAS COMPLEXE")
    print("=" * 70)
    print()
    
    # Définition des matelas (plus de variété)
    matelas_liste = [
        Matelas("MAT001", "Simple 80x190", 190, 80, 20, 15, 20),
        Matelas("MAT002", "Simple 90x190", 190, 90, 22, 18, 18),
        Matelas("MAT003", "Double 140x190", 190, 140, 25, 28, 15),
        Matelas("MAT004", "Queen 160x200", 200, 160, 28, 38, 12),
        Matelas("MAT005", "King 180x200", 200, 180, 30, 45, 8),
        Matelas("MAT006", "Matelas enfant 70x140", 140, 70, 15, 12, 10),
    ]
    
    # Camion plus petit
    camion = Camion(
        id="CAM001",
        nom="Camion 12m³",
        longueur=450,
        largeur=200,
        hauteur=200,
        charge_max=1000
    )
    
    print("MATELAS À LIVRER:")
    print("-" * 70)
    for m in matelas_liste:
        print(f"  • {m.nom}: {m.quantite} unités × {m.poids} kg = {m.quantite * m.poids} kg")
    
    poids_total = sum(m.poids * m.quantite for m in matelas_liste)
    print(f"\nPoids total à livrer: {poids_total} kg")
    print(f"Capacité du camion: {camion.charge_max} kg")
    print(f"Nombre minimum théorique de camions: {poids_total / camion.charge_max:.1f}")
    print()
    
    # Créer l'optimiseur et comparer
    optimiseur = OptimiseurLivraison(matelas_liste, camion)
    resultats = optimiseur.comparer_methodes()
    optimiseur.afficher_comparaison(resultats)
    
    # Afficher le détail de la meilleure solution
    meilleure = min(resultats.items(), key=lambda x: x[1].nombre_camions_utilises)
    print("\nDÉTAIL DE LA MEILLEURE SOLUTION:")
    print(meilleure[1].afficher_resume())


def test_cas_limite():
    """
    Test avec un cas limite (matelas très lourds)
    """
    print("\n\n" + "=" * 70)
    print("TEST D'OPTIMISATION - CAS LIMITE")
    print("=" * 70)
    print()
    
    # Matelas très lourds
    matelas_liste = [
        Matelas("MAT001", "Matelas Luxe King 200x200", 200, 200, 35, 60, 5),
        Matelas("MAT002", "Matelas Mémoire Queen", 200, 160, 32, 50, 8),
        Matelas("MAT003", "Matelas Standard Double", 190, 140, 25, 30, 15),
    ]
    
    camion = Camion(
        id="CAM001",
        nom="Petit Camion",
        longueur=400,
        largeur=200,
        hauteur=180,
        charge_max=800
    )
    
    print("MATELAS À LIVRER:")
    print("-" * 70)
    for m in matelas_liste:
        print(f"  • {m.nom}: {m.quantite} unités × {m.poids} kg")
    
    poids_total = sum(m.poids * m.quantite for m in matelas_liste)
    print(f"\nPoids total: {poids_total} kg")
    print(f"Capacité camion: {camion.charge_max} kg")
    print(f"Minimum théorique: {poids_total / camion.charge_max:.1f} camions")
    print()
    
    optimiseur = OptimiseurLivraison(matelas_liste, camion)
    resultats = optimiseur.comparer_methodes()
    optimiseur.afficher_comparaison(resultats)


if __name__ == "__main__":
    test_optimisation_simple()
    test_optimisation_complexe()
    test_cas_limite()