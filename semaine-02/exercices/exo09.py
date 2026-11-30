import csv

def lire_releves(chemin):
    """
    Renvoie un tuple de deux listes,
    (valides, invalides) qui contiennent respectivement
    valide = [{"numero" :, "mois" :, "kwh" :}]
    invalide = [("numero_ligne", "raison du rejet")]

    Ces raisons sont : mois vide, mois illisible, consommation vide, consommation illisible

    la verification se fait suivant la sequence :  mois, consommation.

    La fonction remonte une FileNotFoundError si le fichier n'existe pas
    Notons que la premiere anomalie rencontree donne la raison du rejet
    """
    valides = []
    invalides = []
   
    with open(chemin, encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier)
        for numero_ligne, ligne in enumerate(lecteur, start= 2):
            if ligne["mois"].strip() == "":
                invalides.append((numero_ligne,"mois vide"))
            else:
                try:
                    mois = int(ligne["mois"])
                except ValueError :
                    invalides.append((numero_ligne,"mois illisible"))
                else :
                    if ligne["kwh"].strip() == "":
                        invalides.append((numero_ligne,"consommation vide"))
                    else :
                        try:
                            kwh = float(ligne["kwh"])
                        except ValueError :
                            invalides.append((numero_ligne,"consommation illisible"))
                        else :
                            valides.append({"numero": ligne["numero"].strip().upper(), "mois": mois, "kwh" : kwh })
        
    return (valides, invalides)


def consommation_par_compteur(valides):

    """
    Renvoie un dictionnaire sous le format {numero: total_kwh}
    """
    conso_compteur={}
    for releve in valides:
        if releve["kwh"] >= 0:
            conso_compteur[releve["numero"]] = conso_compteur.get(releve["numero"], 0) + releve["kwh"]

    return conso_compteur

        

valides, invalides = lire_releves("releves.csv")

total_consommation = consommation_par_compteur(valides)

assert len(valides) == 5, "Le nombre de releves valides est incorrecte"
assert len(invalides) == 2, "Le nombre de releves invalides est incorrecte"
assert valides[2]["numero"] == "C014", "La normalisation a echoue"
assert type(valides[1]["kwh"]) is float, "La conversion en float a echoue"
assert invalides == [(5, "consommation vide"), (6, "consommation illisible")], "La liste des releves invalides est incorrecte de ce qui est attendu "
assert len(total_consommation) == 3, "Le nombre de compteurs dans le dictionnaire est incorrect"
assert total_consommation["C013"] == 215, "Consommation_par_compteur() ne renvoie pas le cumul attendu"
try:
    lire_releves("releves2.csv")
except FileNotFoundError:
    print("Le test sur fichier inexistant a reussi") 
else : 
    raise AssertionError("Le test sur fichier inexistant a echoue")           

print("Tous les tests passent")

