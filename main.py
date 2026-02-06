"""
Programme principal pour l'optimisation de livraison de matelas

Usage:
    python main.py
"""
from models import Matelas, Camion
from optimiseur import OptimiseurLivraison


def exemple_utilisation_personnalisee():
    """
    Exemple d'utilisation avec vos propres données
    Modifiez cette fonction selon vos besoins
    """
    
    # ========================================================================
    # CONFIGURATION - Modifiez ces valeurs selon vos besoins
    # ========================================================================
    
    # Définition des matelas à livrer
    # Format: Matelas(id, nom, longueur_cm, largeur_cm, epaisseur_cm, poids_kg, quantite)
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
    
    # Définition du camion disponible
    # Format: Camion(id, nom, longueur_cm, largeur_cm, hauteur_cm, charge_max_kg)
    camion = Camion(
        id="CAM001",
        nom="Camion Standard 20m³",
        longueur=600,
        largeur=240,
        hauteur=240,
        charge_max=1500
    )
    
    # ========================================================================
    # OPTIMISATION
    # ========================================================================
    
    print("=" * 80)
    print("OPTIMISATION DE LIVRAISON DE MATELAS")
    print("=" * 80)
    print()
    
    # Afficher les données d'entrée
    print("MATELAS À LIVRER:")
    print("-" * 80)
    for m in matelas_liste:
        print(f"  • {m.nom}")
        print(f"    Dimensions: {m.longueur}cm × {m.largeur}cm × {m.epaisseur}cm")
        print(f"    Poids unitaire: {m.poids} kg")
        print(f"    Quantité: {m.quantite} unités")
        print(f"    Poids total: {m.poids * m.quantite} kg")
        print()
    
    poids_total = sum(m.poids * m.quantite for m in matelas_liste)
    print(f"POIDS TOTAL À LIVRER: {poids_total} kg")
    print()
    
    print("CAMION DISPONIBLE:")
    print("-" * 80)
    print(f"  • {camion.nom}")
    print(f"    Dimensions: {camion.longueur}cm × {camion.largeur}cm × {camion.hauteur}cm")
    print(f"    Capacité de charge: {camion.charge_max} kg")
    print(f"    Volume: {camion.volume_total / 1_000_000:.2f} m³")
    print()
    
    # Calcul théorique minimum
    nb_min_theorique = poids_total / camion.charge_max
    print(f"NOMBRE MINIMUM THÉORIQUE DE CAMIONS: {nb_min_theorique:.2f}")
    print()
    
    # Créer l'optimiseur
    optimiseur = OptimiseurLivraison(matelas_liste, camion)
    
    # Comparer toutes les méthodes d'optimisation
    print("=" * 80)
    print("COMPARAISON DES MÉTHODES D'OPTIMISATION")
    print("=" * 80)
    print()
    
    resultats = optimiseur.comparer_methodes()
    optimiseur.afficher_comparaison(resultats)
    
    # Trouver et afficher la meilleure solution
    meilleure = min(resultats.items(), key=lambda x: x[1].nombre_camions_utilises)
    nom_meilleure = meilleure[0]
    livraison_meilleure = meilleure[1]
    
    print()
    print("=" * 80)
    print(f"SOLUTION OPTIMALE (Méthode: {nom_meilleure})")
    print("=" * 80)
    print(livraison_meilleure.afficher_resume())
    
    # Vérifications finales
    print()
    print("=" * 80)
    print("VÉRIFICATIONS")
    print("=" * 80)
    if livraison_meilleure.tous_matelas_livres:
        print("✓ Tous les matelas sont bien livrés")
    else:
        print("✗ ATTENTION: Certains matelas ne sont pas livrés!")
    
    for i, chargement in enumerate(livraison_meilleure.chargements_camions, 1):
        if chargement.est_valide():
            print(f"✓ Camion {i}: Chargement valide (poids respecté)")
        else:
            print(f"✗ Camion {i}: ERREUR - Dépassement de charge!")
    
    print()
    print("=" * 80)
    print(f"RÉSULTAT FINAL: {livraison_meilleure.nombre_camions_utilises} CAMION(S) NÉCESSAIRE(S)")
    print("=" * 80)


def exemple_interactif():
    """
    Mode interactif pour saisir ses propres données
    """
    print("=" * 80)
    print("MODE INTERACTIF - OPTIMISATION DE LIVRAISON")
    print("=" * 80)
    print()
    
    # Saisie du camion
    print("CONFIGURATION DU CAMION")
    print("-" * 80)
    try:
        cam_nom = input("Nom du camion (ex: Camion Standard): ").strip() or "Camion Standard"
        cam_long = float(input("Longueur en cm (ex: 600): ") or 600)
        cam_larg = float(input("Largeur en cm (ex: 240): ") or 240)
        cam_haut = float(input("Hauteur en cm (ex: 240): ") or 240)
        cam_charge = float(input("Charge maximale en kg (ex: 1500): ") or 1500)
        
        camion = Camion("CAM001", cam_nom, cam_long, cam_larg, cam_haut, cam_charge)
        print(f"\n✓ Camion configuré: {camion}")
    except Exception as e:
        print(f"\n✗ Erreur lors de la saisie: {e}")
        return
    
    # Saisie des matelas
    print("\n")
    print("CONFIGURATION DES MATELAS")
    print("-" * 80)
    matelas_liste = []
    
    try:
        nb_types = int(input("Combien de types de matelas différents? (ex: 3): ") or 3)
        
        for i in range(nb_types):
            print(f"\nMatelas type {i+1}:")
            nom = input(f"  Nom (ex: Matelas Simple): ").strip() or f"Matelas {i+1}"
            longueur = float(input(f"  Longueur en cm (ex: 190): ") or 190)
            largeur = float(input(f"  Largeur en cm (ex: 90): ") or 90)
            epaisseur = float(input(f"  Épaisseur en cm (ex: 25): ") or 25)
            poids = float(input(f"  Poids en kg (ex: 20): ") or 20)
            quantite = int(input(f"  Quantité à livrer (ex: 10): ") or 10)
            
            matelas = Matelas(f"MAT{i+1:03d}", nom, longueur, largeur, epaisseur, poids, quantite)
            matelas_liste.append(matelas)
            print(f"  ✓ {matelas}")
    
    except Exception as e:
        print(f"\n✗ Erreur lors de la saisie: {e}")
        return
    
    # Optimisation
    print("\n")
    print("=" * 80)
    print("OPTIMISATION EN COURS...")
    print("=" * 80)
    
    optimiseur = OptimiseurLivraison(matelas_liste, camion)
    resultats = optimiseur.comparer_methodes()
    optimiseur.afficher_comparaison(resultats)
    
    # Meilleure solution
    meilleure = min(resultats.items(), key=lambda x: x[1].nombre_camions_utilises)
    print()
    print(meilleure[1].afficher_resume())


def menu_principal():
    """
    Menu principal du programme
    """
    print()
    print("=" * 80)
    print("SYSTÈME D'OPTIMISATION DE LIVRAISON DE MATELAS")
    print("=" * 80)
    print()
    print("Choisissez une option:")
    print("  1. Utiliser l'exemple prédéfini")
    print("  2. Mode interactif (saisir vos propres données)")
    print("  3. Quitter")
    print()
    
    choix = input("Votre choix (1-3): ").strip()
    
    if choix == "1":
        print()
        exemple_utilisation_personnalisee()
    elif choix == "2":
        print()
        exemple_interactif()
    elif choix == "3":
        print("\nAu revoir!")
    else:
        print("\nChoix invalide. Veuillez réessayer.")
        menu_principal()


if __name__ == "__main__":
    menu_principal()