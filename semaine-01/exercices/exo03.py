consommations = [210, 95]
conso_totale = 0
max_conso = None
nbr_mois = 0



for i,c in enumerate(consommations, start=1):
    if c >= 0: #  exclut les valeurs négatives et aussi nan, car toute comparaison avec nan est fausse
        if max_conso is None or c > max_conso:
            max_conso = c
            indice_max_conso = i

        conso_totale += c
        nbr_mois += 1
if nbr_mois > 0:
    conso_moyenne = conso_totale / nbr_mois
    print(f"La consommation totale est : {conso_totale}")
    print("------------------")
    print(f"La consommation maximale est : {max_conso} et atteinte au mois {indice_max_conso}")
    print("------------------")
    print(f"La consommation moyenne est : {conso_moyenne}")
else :
    print("Aucune consommation valide n'a été enregistrée")