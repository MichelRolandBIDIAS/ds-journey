consommations = [float("nan"), -15]
budget = -10

total_conso = 0
i = 0

if budget <= 0:
    raise ValueError("Le budget doit être un nombre positif")
while i < len(consommations):

    if consommations[i] >= 0:  # exclut les valeurs négatives et aussi nan, car toute comparaison avec nan est fausse
        total_conso += consommations[i]
    i += 1
    if total_conso > budget:
        break
       
if total_conso > budget:
    print(f"Budget de {budget} kWh dépassé au mois {i} (cumul : {total_conso} kWh)")
else:
    print(f"Budget de {budget} kWh jamais dépassé (cumul : {total_conso} kWh)")
