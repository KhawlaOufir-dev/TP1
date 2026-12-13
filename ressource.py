
import gc


class Ressource:
    def __init__(self, nom: str):
        self.nom = nom
        print(f"[INIT] Création de la ressource '{nom}'")

    def __del__(self):
        """Appelé lors de la destruction de l'objet."""
        print(f"[DEL] Destruction de la ressource '{self.nom}'")

    def utiliser(self):
        print(f"[USE] Utilisation de '{self.nom}'")


# Test
r = Ressource("Fichier de données")

r.utiliser()

# Suppression de l'objet
del r

# Forçage du garbage collector
gc.collect()
