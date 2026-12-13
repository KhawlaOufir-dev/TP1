# TP – Programmation Orientée Objet (POO) en Python

## 1. Présentation du projet

Ce projet regroupe 10 exercices pratiques réalisés dans le cadre de l'apprentissage de la programmation orientée objet (POO) avec Python.

L'objectif est de comprendre et de mettre en pratique les principaux concepts de la POO à travers des exemples concrets : gestion de données, manipulation d'objets, encapsulation, méthodes spéciales, décorateurs et gestion des ressources.

## 2. Structure du projet

```text
POO_Python/
│
├── Exercice1/
│   └── compteur_page.py
│
├── Exercice2/
│   └── article.py
│
├── Exercice3/
│   ├── contact.py
│   └── carnet.py
│
├── Exercice4/
│   └── cercle.py
│
├── Exercice5/
│   └── journal.py
│
├── Exercice6/
│   └── convertisseur.py
│
├── Exercice7/
│   └── ressource.py
│
├── Exercice8/
│   └── vecteur.py
│
├── Exercice9/
│   └── produit.py
│
└── Exercice10/
    └── validateurs.py
```

## 3. Description des exercices

### Exercice 1 – Compteur de visites de pages

**Fichier :** `compteur_page.py`

Création d'une classe `CompteurPage` permettant de suivre le nombre de visites de chaque page et le nombre total de visites.

**Concepts abordés :**
- Attributs de classe.
- Attributs d'instance.
- Constructeur `__init__()`.
- Méthodes d'instance.

### Exercice 2 – Gestion d'inventaire d'articles

**Fichier :** `article.py`

Création d'une classe `Article` pour gérer les informations d'un article, son prix, son stock et la valeur totale du stock.

**Concepts abordés :**
- Classes et objets.
- Attributs et méthodes.
- Calculs avec les attributs.
- Méthode spéciale `__str__()`.
- Validation des données.

### Exercice 3 – Carnet d'adresses minimal

**Fichiers :** `contact.py` et `carnet.py`

Création d'un carnet d'adresses permettant d'ajouter et de rechercher des contacts.

**Concepts abordés :**
- Composition entre classes.
- Utilisation de `@property`.
- Méthode spéciale `__repr__()`.
- Gestion d'une liste d'objets.
- Redéfinition de `__len__()`.

**Remarque :** les deux fichiers doivent être placés dans le même dossier pour permettre l'importation de la classe `Contact`.

### Exercice 4 – Calculatrice géométrique pour cercles

**Fichier :** `cercle.py`

Création d'une classe `Cercle` permettant de calculer l'aire et le périmètre d'un cercle.

**Concepts abordés :**
- Encapsulation.
- Propriétés avec `@property`.
- Getter et setter.
- Validation des attributs.
- Utilisation du module `math`.

### Exercice 5 – Journal de tâches avec gestion de contexte

**Fichier :** `journal.py`

Création d'une classe `JournalTaches` permettant d'enregistrer des tâches dans un fichier texte et de gérer automatiquement son ouverture et sa fermeture.

**Concepts abordés :**
- Gestion des fichiers.
- Gestionnaire de contexte `with`.
- Méthodes spéciales `__enter__()` et `__exit__()`.
- Gestion des exceptions.

### Exercice 6 – Convertisseur de devises

**Fichier :** `convertisseur.py`

Création d'une classe `Convertisseur` permettant de convertir des euros en dirhams et inversement.

**Concepts abordés :**
- Attributs de classe.
- Méthodes statiques avec `@staticmethod`.
- Méthodes de classe avec `@classmethod`.
- Modification d'un attribut de classe.

### Exercice 7 – Gestion de la mémoire et du cycle de vie

**Fichier :** `ressource.py`

Création d'une classe `Ressource` pour observer le cycle de vie d'un objet et son comportement lors de sa destruction.

**Concepts abordés :**
- Constructeur `__init__()`.
- Destructeur `__del__()`.
- Suppression de références avec `del`.
- Ramasse-miettes avec le module `gc`.

### Exercice 8 – Opérateurs personnalisés (Dunder Methods)

**Fichier :** `vecteur.py`

Création d'une classe `Vecteur2D` permettant de manipuler des vecteurs avec les opérateurs arithmétiques et de comparaison.

**Concepts abordés :**
- Surcharge des opérateurs.
- Méthodes spéciales `__add__()`, `__sub__()`, `__mul__()`.
- Comparaison avec `__eq__()`.
- Représentation d'objets avec `__repr__()`.

### Exercice 9 – Classes de données avec dataclasses

**Fichier :** `produit.py`

Création d'une classe `Produit` avec le décorateur `@dataclass` pour simplifier la définition et la gestion des objets.

**Concepts abordés :**
- Module `dataclasses`.
- Décorateur `@dataclass`.
- Valeurs par défaut.
- `field(default_factory=list)`.
- Comparaison automatique des objets.

### Exercice 10 – Validation avancée avec des décorateurs

**Fichier :** `validateurs.py`

Création d'un décorateur paramétré `valider_positif` permettant de vérifier que certains arguments d'une fonction sont des nombres positifs.

**Concepts abordés :**
- Décorateurs en Python.
- Décorateurs avec paramètres.
- Fonctions imbriquées.
- `*args` et `**kwargs`.
- Module `functools`.
- Préservation des métadonnées avec `functools.wraps`.

## 4. Technologies et modules utilisés

-