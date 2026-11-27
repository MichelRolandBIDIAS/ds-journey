import csv

def lire_releves(chemin):
    """
    Renvoie un tuple de deux listes,
    (valides, invalides) qui contiennent respectivement
    valide = [{"numero" :, "mois" :, "kwh" :}]
    invalide = [("numero_ligne", "raison du rejet")]

    Ces raisons sont : mois vide, mois illisible, consommation vide, consommation illisible

    la verification se fait suivant la sequence :  mois, consommation.

    La fonction remonte une FileNoteFoundError si le fichier n'existe pas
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
        

valides, invalides = lire_releves("releves_mois.csv")

print(invalides)

assert len(valides) == 5, "Le nombre de releves valides est incorrecte"
assert len(invalides) == 4, "Le nombre de releves invalides est incorrecte"
assert valides[2]["numero"] == "C014", "La normalisation a echoue"
assert type(valides[1]["kwh"]) is float, "La conversion en float a echoue"
assert invalides == [(5, "consommation vide"), (6, "consommation illisible"), (9, "mois illisible"), (10, "mois vide")], "La liste des releves invalides est incorrecte de ce qui est attendu "

try:
    lire_releves("releves2.csv")
except FileNotFoundError:
    print("Le test sur fichier inexistant a reussi") 
else : 
    raise AssertionError("Le test sur fichier inexistant a echoue")           

print("Tous les tests passent")

