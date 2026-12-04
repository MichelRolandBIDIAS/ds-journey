
import csv
def lire_releves(chemin):
    """
    Renvoie un tuple de deux listes,
    (valides, invalides) qui contiennent respectivement
    valide = [{"numero" :, "mois" :, "kwh" :}]
    invalide = [("numero_ligne", "numero", "raison du rejet")]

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
                invalides.append((ligne["numero"].strip().upper(), "mois vide"))
            else:
                try:
                    mois = int(ligne["mois"])
                except ValueError :
                    invalides.append((numero_ligne, ligne["numero"].strip().upper(), "mois illisible"))
                else :
                    if ligne["kwh"].strip() == "":
                        invalides.append((numero_ligne, ligne["numero"].strip().upper(), "consommation vide"))
                    else :
                        try:
                            kwh = float(ligne["kwh"])
                        except ValueError :
                            invalides.append((numero_ligne, ligne["numero"].strip().upper(), "consommation illisible"))
                        else :
                            valides.append({"numero": ligne["numero"].strip().upper(), "mois": mois, "kwh" : kwh })
        
    return (valides, invalides)

