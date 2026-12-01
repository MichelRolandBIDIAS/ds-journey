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
