from inventaire import Inventaire
from pathlib import Path

inventaire_01 = Inventaire(Path(__file__).parent / "data" / "releves.csv", ["c013", "C014", "C015", "C017"])


assert len(inventaire_01.invalides) == 2, "Le nombre de releves invalides est incorrect"
assert len(inventaire_01.compteurs) == 3, "Le nombre de compteurs dans le dictionnaire est incorrect"
assert len(inventaire_01.compteurs["C013"].releves) == 3, "Le nombre de releves du compteur C013 est incorrect"
assert inventaire_01.compteurs["C013"].consommation_totale() == 215, "La consommation totale du compteur C013 est incorrecte"

assert inventaire_01.attendus == {"C013", "C014", "C015", "C017"}, "L'ensemble des compteurs attendus est incorrect"

print("Tous les tests passent")