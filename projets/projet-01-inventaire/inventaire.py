
from lecture import lire_releves
from compteur import Compteur
from controles import compteurs_en_double, compteurs_inattendus,compteurs_manquants

class Inventaire:
    """
    
    """

    def __init__(self, chemin, attendus):
       valides, invalides = lire_releves(chemin)
       self.invalides = invalides
       self.attendus = set()
       self.compteurs = {}

       for numero_attendu in attendus :
          self.attendus.add(numero_attendu.strip().upper())

       for releve in valides:
        numero = releve["numero"]
        if numero not in self.compteurs :
           self.compteurs[numero]= Compteur(numero)
               
        self.compteurs[numero].ajouter_releve(releve["kwh"])
           
       
          
               
           