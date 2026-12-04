from inventaire import Inventaire
from pathlib import Path

inventaire_01 = Inventaire(Path(__file__).parent / "data" / "releves.csv", ["c013", "C014", "C015", "C017"])

inventaire_02 = Inventaire(Path(__file__).parent / "data" / "releves_doublons.csv", ["c013", "C014", "C015", "C017", "C018", "C019"])



assert len(inventaire_01.invalides) == 2, "Le nombre de releves invalides est incorrect"
assert len(inventaire_01.compteurs) == 3, "Le nombre de compteurs dans le dictionnaire est incorrect"
assert len(inventaire_01.compteurs["C013"].releves) == 3, "Le nombre de releves du compteur C013 est incorrect"
assert inventaire_01.compteurs["C013"].consommation_totale() == 215, "La consommation totale du compteur C013 est incorrecte"
assert len(inventaire_01.invalides[0]) == 3, "Le format du releve invalide est incorrect"
assert inventaire_01.attendus == {"C013", "C014", "C015", "C017"}, "L'ensemble des compteurs attendus est incorrect"

assert inventaire_01.invalides == [(5, "C014", "consommation vide"), (6, "C015", "consommation illisible")], "Le contenu de la liste des releves invalides est incorrect"
assert inventaire_01.compteurs_manquants() == {"C015", "C017"}, "Le set des compteurs manquants est incorrect"
assert inventaire_01.compteurs_inattendus() == {"C016"}, "Le set des compteurs inattendus est incorrect"
assert inventaire_01.diagnostic() == {"C013": "releve", "C014": "releve", "C015": "releve invalide", "C017": "non releve"}, "Le diagnostic est incorrect"
assert inventaire_01.doublons == set(), "Le set des compteurs en double est incorrect"


assert inventaire_02.doublons == {("C013", 1), ("C018", 1), ("C019", 1)}, "Le set des compteurs en double est incorrect"
assert len(inventaire_02.compteurs["C019"].releves) == 1, "Le nombre de releves du compteur C019 est incorrect"
assert inventaire_02.compteurs["C019"].consommation_totale() == 90, "La consommation totale du compteur C019 est incorrecte"
assert inventaire_02.compteurs["C014"].consommation_totale() == 300, "La consommation totale du compteur C014 est incorrecte"
assert inventaire_02.diagnostic()["C013"] == "releve en double", "Le diagnostic du compteur C013 est incorrect"
assert inventaire_02.diagnostic()["C019"] == "releve", "Le diagnostic du compteur C019 est incorrect"
assert "C013" not in inventaire_02.compteurs, "Le compteur C013 ne devrait pas etre maintenu dans le dictionnaire des compteurs car il est en double"
assert "C018" not in inventaire_02.compteurs, "Le compteur C018 ne devrait pas etre maintenu dans le dictionnaire des compteurs car il est en double"
assert "C018" in inventaire_02.numero_invalides, "Le compteur C018 devrait etre dans le set des compteurs invalides car il a une saisie illisible"
assert "C018" in inventaire_02.numero_doublons, "Le compteur C018 devrait etre dans le set des compteurs en double car il est en double"
assert inventaire_02.diagnostic()["C018"] == "releve invalide", "Le diagnostic du compteur C018 est incorrect"

print("Tous les tests passent")