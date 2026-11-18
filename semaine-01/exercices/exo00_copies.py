import copy

a = [[1, 2], [3, 4]] 
b = a.copy() 
assert a[1] is b[1], "Les sous-listes sont des copies indépendantes"
b[1].append(5) 
assert a==[[1, 2], [3, 4, 5]], "La modification de la copie n'affecte pas l'original"

b = copy.deepcopy(a) 
assert a[1] is not b[1], "Les sous-listes ne sont pas des copies indépendantes"
b[1].append(5) 
assert a==[[1, 2], [3, 4, 5]], "La modification de la copie affecte l'original"

print("Tous les tests passent")