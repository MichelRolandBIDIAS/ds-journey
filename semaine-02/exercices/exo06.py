def mediane(valeurs):

    """Calcule la médiane d'une liste de valeurs numériques. 
    La médiane est la valeur qui sépare la moitié supérieure 
    de la moitié inférieure d'un ensemble de données. 
    Si le nombre de valeurs est pair, 
    la médiane est la moyenne des deux valeurs centrales. """

    if not valeurs:
        raise ValueError("La liste ne doit pas être vide")
    valeurs_tries = sorted(valeurs)
    n = len(valeurs_tries)
    if n % 2 == 1:
        return valeurs_tries[n // 2]    
    else:
        return (valeurs_tries[n // 2 - 1] + valeurs_tries[n // 2]) / 2


def mois_depassement(consommations, budget):
    
    """Retourne le mois où le budget est dépassé, 
    ou None si le budget n'est jamais dépassé.
    les valeurs invalides n'entrent pas dans le cumul, 
    mais elles comptent dans le calendrier.
    
    Erreur de type ValueError est levée si le budget est négatif ou nul."""

    if budget <= 0:
        raise ValueError("Le budget doit être un nombre strictement positif")
   
    total_conso = 0
    for i, conso in enumerate(consommations, start=1):
        if conso >= 0:  # exclut les valeurs négatives et aussi nan, car toute comparaison avec nan est fausse
            total_conso += conso
            if total_conso > budget:
                return i  # on retourne le mois (1-indexé) où le budget est dépassé
    return None


assert mediane([3, 1, 2]) == 2, "mediane() ne retourne pas la valeur centrale pour une liste à nombre impair d'éléments"
assert mediane([10, 20, 30, 40]) == 25, "mediane() ne retourne pas la moyenne des deux valeurs centrales pour une liste à nombre pair d'éléments"
assert mediane([7]) == 7, "mediane() ne retourne pas la valeur unique pour une liste à un élément"
my_list = [3, 1, 2]
assert mediane(my_list) == 2, "mediane() ne retourne pas la valeur centrale pour une liste à nombre impair d'éléments"
assert my_list == [3, 1, 2], "mediane() a modifié la liste reçue"

try:
    mediane([])
except ValueError:
    print("Le test de la liste vide a réussi")
else:
    raise AssertionError("Le test de la liste vide a échoué")


conso = [120, 95, 0, 210, 180, 0, 160, -15, float("nan")]
assert mois_depassement(conso, 500) == 5, "mois_depassement() ne retourne pas le mois correct où le budget est dépassé"
assert mois_depassement(conso, 5000) is None, "mois_depassement() ne retourne pas None lorsque le budget n'est jamais dépassé"
assert mois_depassement(conso, 425) == 5, "mois_depassement() compte un cumul egal au budget, au mois 4 comme depassement"
assert mois_depassement([float("nan"), -15], 500) is None, "mois_depassement() ne retourne pas None pour une liste contenant des valeurs invalides"

try:
    mois_depassement(conso, -10)
except ValueError:
    print("Le test du budget négatif a réussi")
else:
    raise AssertionError("Le test du budget négatif a échoué")



print("Tous les tests passent")