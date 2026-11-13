consommations = [120, 95, 0, 210, 180, 0, 160, -15, float("nan")]
budget = 500

total_conso = 0
i = 0

while total_conso <= budget and i < len(consommations):
    if consommations[i] >= 0:  # exclut les valeurs négatives et aussi nan, car toute comparaison avec nan est fausse
        total_conso += consommations[i]
    i += 1

if total_conso > budget:
    print(f"Budget de {budget} kWh dépassé au mois {i} (cumul : {total_conso} kWh)")
else:
    print(f"Budget de {budget} kWh jamais dépassé (cumul : {total_conso} kWh)")
