from abc import ABC, abstractmethod
from dataclasses import dataclass

# PARTIE 1 : DÉFINITION DE L'INTERFACE (LE CONTRAT)

class Boisson(ABC):
    @abstractmethod
    def cout(self) -> float:
        pass

    @abstractmethod
    def description(self) -> str:
        pass

# PARTIE 4 : Surcharge de l'opérateur 
    def __add__(self, other):
        if isinstance(other, Boisson):
            return BoissonCombinee(self, other)
        return NotImplemented

# PARTIE 2 : LES BOISSONS DE BASE (CONCRÈTES)

class Cafe(Boisson):
    def cout(self): return 2.0
    def description(self): return "Café simple"

class The(Boisson):
    def cout(self): return 1.5
    def description(self): return "Thé"

class Chocolat(Boisson):
    def cout(self): return 2.5
    def description(self): return "Chocolat Chaud"

# Classe interne pour gérer le résultat de Boisson1 + Boisson2
class BoissonCombinee(Boisson):
    def __init__(self, b1, b2):
        self.b1, self.b2 = b1, b2
    def cout(self): return self.b1.cout() + self.b2.cout()
    def description(self): return f"{self.b1.description()} + {self.b2.description()}"

# PARTIE 3 : LES DÉCORATEURS 

class DecorateurBoisson(Boisson):
    def __init__(self, boisson: Boisson):
        self._boisson = boisson

class Lait(DecorateurBoisson):
    def cout(self): return self._boisson.cout() + 0.5
    def description(self): return self._boisson.description() + ", Lait"

class Sucre(DecorateurBoisson):
    def cout(self): return self._boisson.cout() + 0.2
    def description(self): return self._boisson.description() + ", Sucre"

class Caramel(DecorateurBoisson):
    def cout(self): return self._boisson.cout() + 0.8
    def description(self): return self._boisson.description() + ", Caramel"

# PARTIE 4 : MODÈLE DE DONNÉES (CLIENT)

@dataclass
class Client:
    nom: str
    numero: int
    points_fidelite: int = 0

# PARTIE 5 : SYSTÈME DE GESTION DES COMMANDES

class Commande:
    def __init__(self, client: Client):
        self.client = client
        self.boissons = []

    def ajouter_boisson(self, boisson: Boisson):
        self.boissons.append(boisson)

    def calculer_total(self):
        return sum(b.cout() for b in self.boissons)

    def afficher(self):
        print(f"\n{''*40}")
        print(f"REÇU POUR : {self.client.nom.upper()}")
        for b in self.boissons:
            print(f"• {b.description().ljust(25)} | {b.cout():.2f} DH")
        print(f"TOTAL À PAYER : {self.calculer_total():.2f} DH")
       

#  fidélité pour l'héritage multiple
class Fidelite:
    def ajouter_points(self, client: Client, montant: float):
        points = int(montant)
        client.points_fidelite += points
        print(f"\n Points Fidélité : +{points} (Total: {client.points_fidelite})")

# Classe finale utilisant l'héritage multiple
class CommandeFidele(Commande, Fidelite):
    def valider(self):
        self.afficher()
        self.ajouter_points(self.client, self.calculer_total())
        print("Commande clôturée.")

# PARTIE 6 : INTERFACE UTILISATEUR INTERACTIVE (MAIN)

def menu_boisson():
    """Crée une boisson personnalisée par l'utilisateur."""
    print("\n CHOIX DE LA BOISSON ")
    print("1. Café (2.0 DH)\n2. Thé (1.5 DH)\n3. Chocolat (2.5 DH)")
    choix = input("Sélection (1-3) : ")
    
    b = Cafe() if choix == "1" else (The() if choix == "2" else Chocolat())

    while True:
        print(f"\nOptionnel : {b.description()} ({b.cout():.2f} DH)")
        print("1. + Lait (0.5)\n2. + Sucre (0.2)\n3. + Caramel (0.8)\n4. Terminer")
        opt = input("Ajouter ? (1-4) : ")
        if opt == "1": b = Lait(b)
        elif opt == "2": b = Sucre(b)
        elif opt == "3": b = Caramel(b)
        elif opt == "4": break
    return b

if __name__ == "__main__":
    print(" BIENVENUE AU CAFÉ ☕")
    nom = input("Nom du client : ")
    id_c = input("ID Client : ")
    user = Client(nom=nom, numero=int(id_c))
    
    cmd = CommandeFidele(user)

    while True:
        cmd.ajouter_boisson(menu_boisson())
        if input("\nAjouter une autre boisson ? (o/n) : ").lower() != 'o':
            break


    cmd.valider()
