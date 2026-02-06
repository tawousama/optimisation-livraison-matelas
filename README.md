# Système d'Optimisation de Livraison de Matelas 🛏️🚚

Programme Python pour optimiser le chargement de matelas dans des camions en minimisant le nombre de camions nécessaires.


## 🎯 Vue d'ensemble

Ce programme résout le problème d'optimisation du chargement de matelas en respectant la contrainte de poids maximum des camions. Il propose plusieurs algorithmes et compare leurs performances pour trouver la meilleure solution.

### Objectif principal
**Minimiser le nombre de camions utilisés** pour livrer tous les matelas tout en respectant la capacité de charge de chaque camion.

## ✨ Fonctionnalités

- ✅ Modélisation orientée objet (Matelas, Camion, Livraison)
- ✅ Trois algorithmes d'optimisation différents
- ✅ Comparaison automatique des méthodes
- ✅ Respect de la contrainte de poids maximum
- ✅ Rapports détaillés avec taux de remplissage
- ✅ Mode interactif pour saisie personnalisée
- ✅ Vérification automatique des contraintes

## 🏗️ Architecture

Le projet est organisé en plusieurs modules :

```
├── models.py          # Classes de données (Matelas, Camion, Livraison)
├── optimiseur.py      # Algorithmes d'optimisation
├── main.py            # Programme principal avec menu
├── exemple.py         # Exemples d'utilisation des modèles
├── test_optimisation.py  # Tests des algorithmes
└── README.md          # Documentation
```

### Classes principales

#### `Matelas`
Représente un type de matelas avec :
- Dimensions (longueur, largeur, épaisseur en cm)
- Poids (en kg)
- Quantité à livrer

#### `Camion`
Représente un camion avec :
- Dimensions de l'espace de chargement (en cm)
- Capacité de charge maximale (en kg)

#### `Livraison`
Représente une livraison complète avec :
- Liste des matelas à livrer
- Liste des camions utilisés
- Chargement détaillé de chaque camion
- Méthodes de vérification et d'affichage

## 🚀 Installation

### Prérequis
- Python 3.7 ou supérieur



## 💻 Utilisation

### Mode simple (exemple prédéfini)

```bash
python main.py
```

Choisissez l'option 1 pour utiliser l'exemple prédéfini.

### Mode interactif

```bash
python main.py
```

Choisissez l'option 2 et suivez les instructions pour :
1. Configurer votre camion
2. Ajouter vos types de matelas
3. Lancer l'optimisation

### Utilisation programmatique

```python
from models import Matelas, Camion
from optimiseur import OptimiseurLivraison

# Définir les matelas
matelas_liste = [
    Matelas("MAT001", "Simple 90x190", 190, 90, 25, 20, 15),
    Matelas("MAT002", "Double 140x190", 190, 140, 25, 30, 12),
]

# Définir le camion
camion = Camion("CAM001", "Camion Standard", 600, 240, 240, 1500)

# Optimiser
optimiseur = OptimiseurLivraison(matelas_liste, camion)
livraison = optimiseur.optimiser(methode="greedy_poids")

# Afficher le résultat
print(livraison.afficher_resume())
```

### Comparer les méthodes

```python
# Comparer toutes les méthodes
resultats = optimiseur.comparer_methodes()
optimiseur.afficher_comparaison(resultats)

# Obtenir la meilleure solution
meilleure = min(resultats.items(), key=lambda x: x[1].nombre_camions_utilises)
print(meilleure[1].afficher_resume())
```


## 🧮 Algorithmes d'optimisation

### 1. Glouton par poids (`greedy_poids`)

**Principe** : Charge les matelas en priorité par poids décroissant.

**Avantages** :
- Simple et rapide
- Bonne utilisation de la capacité de charge
- Efficace pour des matelas de poids variés

**Fonctionnement** :
1. Trier les matelas par poids décroissant
2. Pour chaque camion, charger autant de matelas lourds que possible
3. Puis les moins lourds pour remplir l'espace restant

### 2. Glouton par densité (`greedy_ratio`)

**Principe** : Charge les matelas en priorité par densité (poids/volume).

**Avantages** :
- Équilibre entre poids et volume
- Utile si le volume devient limitant

**Fonctionnement** :
1. Calculer le ratio poids/volume pour chaque type
2. Trier par densité décroissante
3. Charger en priorité les matelas les plus denses

### 3. Meilleur ajustement (`best_fit`)

**Principe** : Pour chaque matelas, choisir le camion le plus rempli qui peut encore l'accueillir.

**Avantages** :
- Minimise les espaces vides
- Excellent taux de remplissage
- Peut donner de meilleurs résultats que les algorithmes gloutons

**Fonctionnement** :
1. Pour chaque matelas individuellement
2. Trouver le camion le plus chargé qui peut encore l'accueillir
3. Si aucun camion ne convient, en créer un nouveau

## 📈 Résultats et rapports

Le programme génère des rapports détaillés incluant :

- **Résumé global**
  - Nombre de camions utilisés
  - Poids total à livrer
  - Validation de la livraison complète

- **Détail par camion**
  - Poids chargé / capacité maximale
  - Volume utilisé / volume total
  - Taux de remplissage (poids et volume)
  - Liste des matelas chargés

- **Comparaison des méthodes**
  - Performance de chaque algorithme
  - Recommandation de la meilleure méthode

## 🔍 Vérifications

Le programme effectue automatiquement les vérifications suivantes :

- ✅ Respect de la charge maximale de chaque camion
- ✅ Tous les matelas sont bien livrés
- ✅ Cohérence des quantités chargées

## 📝 Personnalisation

### Ajouter un nouveau type de matelas

```python
nouveau_matelas = Matelas(
    id="MAT004",
    nom="Matelas King 180x200",
    longueur=200,
    largeur=180,
    epaisseur=30,
    poids=45,
    quantite=5
)
matelas_liste.append(nouveau_matelas)
```

### Modifier les caractéristiques du camion

```python
camion_custom = Camion(
    id="CAM002",
    nom="Grand Camion",
    longueur=700,
    largeur=250,
    hauteur=250,
    charge_max=2000
)
```

## 🎓 Cas d'usage

Ce programme est utile pour :

- **Vendeurs de matelas** : Planifier les livraisons
- **Entreprises de logistique** : Optimiser les tournées
- **Déménageurs** : Calculer le nombre de véhicules nécessaires
- **Études** : Comprendre les problèmes d'optimisation bin packing

## 🔬 Tests

Pour exécuter les tests :

```bash
# Tests de base des modèles
python exemple.py

# Tests complets d'optimisation
python test_optimisation.py
```

## 📊 Complexité

- **Glouton par poids/densité** : O(n log n) où n = nombre de types de matelas
- **Meilleur ajustement** : O(m × k) où m = nombre total de matelas et k = nombre de camions

## 🤝 Contribution

Les améliorations possibles :

- [ ] Ajouter la contrainte de volume (3D bin packing)
- [ ] Implémenter des algorithmes plus sophistiqués (génétiques, recuit simulé)
- [ ] Ajouter une interface graphique
- [ ] Gérer plusieurs types de camions
- [ ] Exporter les résultats en PDF/Excel
- [ ] Visualisation 3D du chargement

---
**Note** : Ce programme suppose que les matelas peuvent être orientés librement et que seule la contrainte de poids est active. Pour des cas plus complexes (contraintes volumétriques, orientation fixe, stabilité), des algorithmes plus sophistiqués seraient nécessaires.
