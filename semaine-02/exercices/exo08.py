class Compteur:
    """Compteur d'un client."""

    def __init__(self, numero):

        if numero.strip() == "":
            raise ValueError("Le numero ne doit pas etre un chaine vide")
        self.numero = numero.strip().upper()  
           
        self.releves = []           

    def ajouter_releve(self, kwh):

        """
        Rajoute a la liste les consommations du compteur
        """  
        self.releves.append(kwh)

    def consommation_totale(self):

        """
        Renvoie la consommation totale en tenant 
        compte juste des mois valides
        """
        total = 0
        for conso in self.releves:
            if conso >= 0 :
                total += conso
        return total 

    def mois_depassement(self, budget):

        """Retourne le mois où le budget est dépassé, 
            ou None si le budget n'est jamais dépassé.
            les valeurs invalides n'entrent pas dans le cumul, 
            mais elles comptent dans le calendrier.
            
            Erreur de type ValueError est levée si le budget est négatif ou nul."""

        
        if budget <= 0:
                raise ValueError("Le budget doit être un nombre strictement positif")
           
        total_conso = 0
        for i, conso in enumerate(self.releves, start=1):
            if conso >= 0:  # exclut les valeurs négatives et aussi nan, car toute comparaison avec nan est fausse
                total_conso += conso
                if total_conso > budget:
                    return i  # on retourne le mois (1-indexé) où le budget est dépassé
        return None



compteur_1 = Compteur("C013")
compteur_2 = Compteur("C014")
compteur_3 = Compteur("C015")

compteur_1.ajouter_releve(120)
compteur_1.ajouter_releve(95)
compteur_1.ajouter_releve(0)
compteur_1.ajouter_releve(210)
compteur_1.ajouter_releve(180)
compteur_1.ajouter_releve(0)
compteur_1.ajouter_releve(160)
compteur_1.ajouter_releve(-15)
compteur_1.ajouter_releve(float("nan"))


compteur_2.ajouter_releve(210)
compteur_2.ajouter_releve(160)
compteur_2.ajouter_releve(10)
compteur_2.ajouter_releve(-10)
compteur_2.ajouter_releve(100)


assert compteur_1.consommation_totale() == 765, "consommation_totale() ne renvoie pas le cumul attendu"
assert compteur_1.mois_depassement(500) == 5, "mois_depassement() ne renvoie pas le mois exacte"
assert compteur_1.releves is not compteur_2.releves, " Les deux releves sont partagees"
assert compteur_2.consommation_totale() == 480, "consommation_totale() ne renvoie pas le cumul attendu"
assert compteur_2.mois_depassement(500) is None, "mois_depassement() ne renvoie pas None alors que le budget n'est jamais dépassé"
assert compteur_3.releves == [], "la liste de releves de ce compteur est partagee avec un autre"
assert Compteur(" c013 ").numero == "C013", "la chaine de normalisation a echoue"

try:
    Compteur("")
except ValueError:
    print("Le test d'un numero de compteur vide a réussi")
else:
    raise AssertionError("Le test d'un numero de compteur vide a échoué")


try:
    Compteur("   ")
except ValueError:
    print("Le test d'un numero de compteur vide a trois espaces a réussi")
else:
    raise AssertionError("Le test d'un numero de compteur vide a trois espaces a échoué")



print("Tous les tests passent")