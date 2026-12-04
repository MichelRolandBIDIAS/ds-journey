from lecture import lire_releves
from compteur import Compteur
from controles import compteurs_en_double, compteurs_inattendus, compteurs_manquants


class Inventaire:
    """
     
     Classe qui represente l'inventaire d'une tournée de relevés de compteurs.
     ces attributs sont :
     - invalides : liste des relevés invalides  
     - attendus : ensemble des compteurs attendus
     - numero_invalides : ensemble des compteurs invalides
     - numero_doublons : ensemble des compteurs en double
     - compteurs : dictionnaire des compteurs relevés, indexé par le numero du compteur, chaque valeur est un objet de la classe Compteur 
     """

    def __init__(self, chemin, attendus):
        valides, invalides = lire_releves(chemin)
        self.valides = valides
        self.invalides = invalides
        self.attendus = set()
        self.compteurs = {}
        couplets_releves = []
        
        for releve in valides:
            couplets_releves.append((releve["numero"], releve["mois"]))
       
        self.doublons = compteurs_en_double(couplets_releves)

        for numero_attendu in attendus:
            self.attendus.add(numero_attendu.strip().upper())

        for releve in valides:
            numero = releve["numero"]
            mois = releve["mois"]
            if (numero, mois) not in self.doublons:
                if numero not in self.compteurs:
                    self.compteurs[numero] = Compteur(numero)

                self.compteurs[numero].ajouter_releve(releve["kwh"])
        
    def diagnostic(self):
        """
        Renvoie un dictionnaire contenant le numero de compteur attendu et le status de ce compteur : "releve", "invalide", "releve en double", "non releve"
        La verification se fait suivant la sequence :  releve, releve invalide, releve en double, non releve.

        cette sequence notamment releve invalie avant releve en double se justifie par le fait 
        qu'une saisie illisible demande une action immediate du technicien, 
        alors qu'un doublon peut etre tranche au bureau.

        note : un compteur peut etre bien releve et en double, dans ce cas le status est "releve en double"
        """
        diagnostics = {}
        self.numero_invalides = set()
        self.numero_doublons = set()
        
        for invalide in self.invalides:
            self.numero_invalides.add(invalide[1])  

        for doublon in self.doublons:
            self.numero_doublons.add(doublon[0])  # on ajoute le numero du compteur en double à l'ensemble des numéros en double

        for numero in self.attendus:
            if numero in self.compteurs:
                diagnostics[numero] = "releve"
            elif numero in self.numero_invalides:
                diagnostics[numero] = "releve invalide"
            elif numero in self.numero_doublons:
                diagnostics[numero] = "releve en double"
            else:
                diagnostics[numero] = "non releve"
        return diagnostics

    def compteurs_manquants(self):
        """
        Renvoie un ensemble contenant les compteurs attendus mais non relevés
        """
        return compteurs_manquants(self.attendus, self.compteurs.keys())

    def compteurs_inattendus(self):
        """
        Renvoie un ensemble contenant les compteurs relevés mais non attendus
        """
        return compteurs_inattendus(self.attendus, self.compteurs.keys())