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
else :
    raise AssertionError("Le test de la liste vide a échoué")


print("Tous les tests passent")
