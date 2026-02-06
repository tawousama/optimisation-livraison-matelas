"""
Algorithme d'optimisation pour minimiser le nombre de camions
"""
from typing import List, Tuple, Dict
from models import Matelas, Camion, ChargementMatelas, ChargementCamion, Livraison
from copy import deepcopy


class OptimiseurLivraison:
    """
    Classe pour optimiser le chargement des matelas en minimisant le nombre de camions
    """
    
    def __init__(self, matelas_liste: List[Matelas], camion: Camion):
        """
        Initialise l'optimiseur
        
        Args:
            matelas_liste: Liste des types de matelas à livrer
            camion: Le type de camion disponible
        """
        self.matelas_liste = matelas_liste
        self.camion = camion
        self.meilleure_solution = None
    
    def optimiser(self, methode: str = "greedy_poids") -> Livraison:
        """
        Optimise le chargement selon la méthode choisie
        
        Args:
            methode: Méthode d'optimisation à utiliser
                - "greedy_poids": Algorithme glouton par poids (priorité aux plus lourds)
                - "greedy_ratio": Algorithme glouton par ratio poids/volume
                - "best_fit": Algorithme de meilleur ajustement
        
        Returns:
            Livraison optimisée
        """
        if methode == "greedy_poids":
            return self._optimiser_greedy_poids()
        elif methode == "greedy_ratio":
            return self._optimiser_greedy_ratio()
        elif methode == "best_fit":
            return self._optimiser_best_fit()
        else:
            raise ValueError(f"Méthode '{methode}' non reconnue")
    
    def _optimiser_greedy_poids(self) -> Livraison:
        """
        Algorithme glouton : remplit chaque camion en priorisant les matelas les plus lourds
        """
        # Créer une copie des matelas restants à charger
        matelas_restants = {m.id: m.quantite for m in self.matelas_liste}
        matelas_dict = {m.id: m for m in self.matelas_liste}
        
        # Trier les matelas par poids décroissant
        matelas_tries = sorted(self.matelas_liste, key=lambda m: m.poids, reverse=True)
        
        chargements_camions = []
        
        # Tant qu'il reste des matelas à charger
        while sum(matelas_restants.values()) > 0:
            chargements_camion_actuel = []
            poids_actuel = 0
            
            # Essayer de charger des matelas dans ce camion
            for matelas in matelas_tries:
                if matelas_restants[matelas.id] > 0:
                    # Calculer combien on peut en charger
                    poids_unitaire = matelas.poids
                    capacite_restante = self.camion.charge_max - poids_actuel
                    nb_possible = int(capacite_restante // poids_unitaire)
                    nb_a_charger = min(nb_possible, matelas_restants[matelas.id])
                    
                    if nb_a_charger > 0:
                        chargements_camion_actuel.append(
                            ChargementMatelas(matelas=matelas, quantite_chargee=nb_a_charger)
                        )
                        poids_actuel += nb_a_charger * poids_unitaire
                        matelas_restants[matelas.id] -= nb_a_charger
            
            # Créer le chargement du camion
            if chargements_camion_actuel:
                chargement = ChargementCamion(
                    camion=self.camion,
                    chargements=chargements_camion_actuel
                )
                chargements_camions.append(chargement)
            else:
                # Si on ne peut rien charger, erreur
                break
        
        # Créer la livraison
        livraison = Livraison(
            matelas_a_livrer=self.matelas_liste,
            camions_disponibles=[self.camion],
            chargements_camions=chargements_camions
        )
        
        return livraison
    
    def _optimiser_greedy_ratio(self) -> Livraison:
        """
        Algorithme glouton : remplit chaque camion en priorisant le meilleur ratio poids/volume
        """
        # Créer une copie des matelas restants à charger
        matelas_restants = {m.id: m.quantite for m in self.matelas_liste}
        
        # Trier les matelas par ratio poids/volume décroissant (densité)
        matelas_tries = sorted(
            self.matelas_liste, 
            key=lambda m: m.poids / m.volume if m.volume > 0 else 0, 
            reverse=True
        )
        
        chargements_camions = []
        
        # Tant qu'il reste des matelas à charger
        while sum(matelas_restants.values()) > 0:
            chargements_camion_actuel = []
            poids_actuel = 0
            
            # Essayer de charger des matelas dans ce camion
            for matelas in matelas_tries:
                if matelas_restants[matelas.id] > 0:
                    # Calculer combien on peut en charger
                    poids_unitaire = matelas.poids
                    capacite_restante = self.camion.charge_max - poids_actuel
                    nb_possible = int(capacite_restante // poids_unitaire)
                    nb_a_charger = min(nb_possible, matelas_restants[matelas.id])
                    
                    if nb_a_charger > 0:
                        chargements_camion_actuel.append(
                            ChargementMatelas(matelas=matelas, quantite_chargee=nb_a_charger)
                        )
                        poids_actuel += nb_a_charger * poids_unitaire
                        matelas_restants[matelas.id] -= nb_a_charger
            
            # Créer le chargement du camion
            if chargements_camion_actuel:
                chargement = ChargementCamion(
                    camion=self.camion,
                    chargements=chargements_camion_actuel
                )
                chargements_camions.append(chargement)
            else:
                break
        
        # Créer la livraison
        livraison = Livraison(
            matelas_a_livrer=self.matelas_liste,
            camions_disponibles=[self.camion],
            chargements_camions=chargements_camions
        )
        
        return livraison
    
    def _optimiser_best_fit(self) -> Livraison:
        """
        Algorithme Best Fit : pour chaque matelas, choisit le camion le plus rempli
        qui peut encore l'accueillir
        """
        # Créer une liste de tous les matelas individuels à charger
        tous_matelas = []
        for matelas_type in self.matelas_liste:
            for _ in range(matelas_type.quantite):
                tous_matelas.append(matelas_type)
        
        # Trier par poids décroissant
        tous_matelas.sort(key=lambda m: m.poids, reverse=True)
        
        # Liste des camions en cours de remplissage
        camions_en_cours = []
        
        # Pour chaque matelas
        for matelas in tous_matelas:
            # Trouver le camion le plus rempli qui peut encore accueillir ce matelas
            meilleur_camion_idx = -1
            meilleur_poids = -1
            
            for idx, chargement_camion in enumerate(camions_en_cours):
                poids_apres = chargement_camion.poids_total + matelas.poids
                if poids_apres <= self.camion.charge_max:
                    if chargement_camion.poids_total > meilleur_poids:
                        meilleur_poids = chargement_camion.poids_total
                        meilleur_camion_idx = idx
            
            # Si aucun camion ne peut accueillir ce matelas, en créer un nouveau
            if meilleur_camion_idx == -1:
                nouveau_chargement = ChargementCamion(
                    camion=self.camion,
                    chargements=[ChargementMatelas(matelas=matelas, quantite_chargee=1)]
                )
                camions_en_cours.append(nouveau_chargement)
            else:
                # Ajouter le matelas au camion trouvé
                camion_trouve = camions_en_cours[meilleur_camion_idx]
                
                # Chercher si ce type de matelas existe déjà dans le chargement
                matelas_trouve = False
                for chargement in camion_trouve.chargements:
                    if chargement.matelas.id == matelas.id:
                        chargement.quantite_chargee += 1
                        matelas_trouve = True
                        break
                
                # Si le type n'existe pas encore, l'ajouter
                if not matelas_trouve:
                    camion_trouve.chargements.append(
                        ChargementMatelas(matelas=matelas, quantite_chargee=1)
                    )
        
        # Créer la livraison
        livraison = Livraison(
            matelas_a_livrer=self.matelas_liste,
            camions_disponibles=[self.camion],
            chargements_camions=camions_en_cours
        )
        
        return livraison
    
    def comparer_methodes(self) -> Dict[str, Livraison]:
        """
        Compare toutes les méthodes d'optimisation et retourne les résultats
        
        Returns:
            Dictionnaire avec les résultats de chaque méthode
        """
        methodes = ["greedy_poids", "greedy_ratio", "best_fit"]
        resultats = {}
        
        for methode in methodes:
            livraison = self.optimiser(methode=methode)
            resultats[methode] = livraison
        
        return resultats
    
    def afficher_comparaison(self, resultats: Dict[str, Livraison]) -> None:
        """
        Affiche une comparaison des différentes méthodes
        """
        print("=" * 70)
        print("COMPARAISON DES MÉTHODES D'OPTIMISATION")
        print("=" * 70)
        print()
        
        noms_methodes = {
            "greedy_poids": "Glouton par poids",
            "greedy_ratio": "Glouton par densité",
            "best_fit": "Meilleur ajustement"
        }
        
        # Tableau comparatif
        print(f"{'Méthode':<25} {'Camions':<10} {'Tous livrés':<15} {'Poids total':<15}")
        print("-" * 70)
        
        for methode, livraison in resultats.items():
            nom = noms_methodes.get(methode, methode)
            nb_camions = livraison.nombre_camions_utilises
            livres = "✓ OUI" if livraison.tous_matelas_livres else "✗ NON"
            poids = f"{livraison.poids_total:.1f} kg"
            
            print(f"{nom:<25} {nb_camions:<10} {livres:<15} {poids:<15}")
        
        # Trouver la meilleure méthode
        meilleure_methode = min(resultats.items(), key=lambda x: x[1].nombre_camions_utilises)
        
        print()
        print(f"🏆 Meilleure méthode : {noms_methodes[meilleure_methode[0]]} "
              f"avec {meilleure_methode[1].nombre_camions_utilises} camion(s)")
        print()