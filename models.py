"""
Models pour l'optimisation de livraison de matelas
"""
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Matelas:
    """
    Représente un type de matelas avec ses caractéristiques
    """
    id: str
    nom: str
    longueur: float  # en cm
    largeur: float   # en cm
    epaisseur: float # en cm
    poids: float     # en kg
    quantite: int    # nombre de matelas de ce type à livrer
    
    @property
    def volume(self) -> float:
        """Calcule le volume d'un matelas en cm³"""
        return self.longueur * self.largeur * self.epaisseur
    
    def __repr__(self):
        return (f"Matelas(id='{self.id}', nom='{self.nom}', "
                f"dim={self.longueur}x{self.largeur}x{self.epaisseur}cm, "
                f"poids={self.poids}kg, qte={self.quantite})")


@dataclass
class Camion:
    """
    Représente un camion avec ses caractéristiques de chargement
    """
    id: str
    nom: str
    longueur: float      # en cm
    largeur: float       # en cm
    hauteur: float       # en cm
    charge_max: float    # en kg
    
    @property
    def volume_total(self) -> float:
        """Calcule le volume total du camion en cm³"""
        return self.longueur * self.largeur * self.hauteur
    
    def __repr__(self):
        return (f"Camion(id='{self.id}', nom='{self.nom}', "
                f"dim={self.longueur}x{self.largeur}x{self.hauteur}cm, "
                f"charge_max={self.charge_max}kg)")


@dataclass
class ChargementMatelas:
    """
    Représente le chargement d'un type de matelas dans un camion
    """
    matelas: Matelas
    quantite_chargee: int
    
    @property
    def poids_total(self) -> float:
        """Calcule le poids total de ce chargement"""
        return self.matelas.poids * self.quantite_chargee
    
    @property
    def volume_total(self) -> float:
        """Calcule le volume total de ce chargement"""
        return self.matelas.volume * self.quantite_chargee


@dataclass
class ChargementCamion:
    """
    Représente le chargement complet d'un camion
    """
    camion: Camion
    chargements: List[ChargementMatelas]
    
    @property
    def poids_total(self) -> float:
        """Calcule le poids total chargé dans le camion"""
        return sum(c.poids_total for c in self.chargements)
    
    @property
    def volume_total(self) -> float:
        """Calcule le volume total chargé dans le camion"""
        return sum(c.volume_total for c in self.chargements)
    
    @property
    def taux_remplissage_poids(self) -> float:
        """Calcule le taux de remplissage en poids (en %)"""
        return (self.poids_total / self.camion.charge_max) * 100
    
    @property
    def taux_remplissage_volume(self) -> float:
        """Calcule le taux de remplissage en volume (en %)"""
        return (self.volume_total / self.camion.volume_total) * 100
    
    def est_valide(self) -> bool:
        """Vérifie si le chargement respecte les contraintes"""
        return self.poids_total <= self.camion.charge_max
    
    def __repr__(self):
        return (f"ChargementCamion(camion={self.camion.nom}, "
                f"poids={self.poids_total:.1f}kg/{self.camion.charge_max}kg, "
                f"nb_types_matelas={len(self.chargements)})")


@dataclass
class Livraison:
    """
    Représente une livraison complète avec plusieurs camions
    """
    matelas_a_livrer: List[Matelas]
    camions_disponibles: List[Camion]
    chargements_camions: List[ChargementCamion]
    
    @property
    def nombre_camions_utilises(self) -> int:
        """Retourne le nombre de camions utilisés"""
        return len(self.chargements_camions)
    
    @property
    def poids_total(self) -> float:
        """Calcule le poids total de tous les matelas à livrer"""
        return sum(m.poids * m.quantite for m in self.matelas_a_livrer)
    
    @property
    def tous_matelas_livres(self) -> bool:
        """Vérifie si tous les matelas sont chargés"""
        # Compte le nombre de matelas chargés par type
        matelas_charges = {}
        for chargement_camion in self.chargements_camions:
            for chargement in chargement_camion.chargements:
                mat_id = chargement.matelas.id
                matelas_charges[mat_id] = matelas_charges.get(mat_id, 0) + chargement.quantite_chargee
        
        # Vérifie que tous les matelas sont livrés
        for matelas in self.matelas_a_livrer:
            if matelas_charges.get(matelas.id, 0) < matelas.quantite:
                return False
        return True
    
    def afficher_resume(self) -> str:
        """Génère un résumé textuel de la livraison"""
        lignes = []
        lignes.append("=" * 70)
        lignes.append("RÉSUMÉ DE LA LIVRAISON")
        lignes.append("=" * 70)
        lignes.append(f"\nNombre de camions utilisés : {self.nombre_camions_utilises}")
        lignes.append(f"Poids total à livrer : {self.poids_total:.1f} kg")
        lignes.append(f"Tous les matelas livrés : {'✓ OUI' if self.tous_matelas_livres else '✗ NON'}")
        
        lignes.append("\n" + "-" * 70)
        lignes.append("DÉTAIL PAR CAMION")
        lignes.append("-" * 70)
        
        for i, chargement in enumerate(self.chargements_camions, 1):
            lignes.append(f"\nCamion {i} - {chargement.camion.nom}")
            lignes.append(f"  Poids : {chargement.poids_total:.1f} kg / {chargement.camion.charge_max} kg "
                         f"({chargement.taux_remplissage_poids:.1f}%)")
            lignes.append(f"  Volume : {chargement.volume_total/1_000_000:.2f} m³ / "
                         f"{chargement.camion.volume_total/1_000_000:.2f} m³ "
                         f"({chargement.taux_remplissage_volume:.1f}%)")
            lignes.append("  Matelas chargés :")
            
            for charg_mat in chargement.chargements:
                lignes.append(f"    - {charg_mat.matelas.nom} : {charg_mat.quantite_chargee} unités "
                             f"({charg_mat.poids_total:.1f} kg)")
        
        lignes.append("\n" + "=" * 70)
        
        return "\n".join(lignes)
    
    def __repr__(self):
        return (f"Livraison(camions_utilisés={self.nombre_camions_utilises}, "
                f"poids_total={self.poids_total:.1f}kg)")