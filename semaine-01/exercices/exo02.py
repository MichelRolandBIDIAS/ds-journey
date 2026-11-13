consommations = [120, 95, 0, 210, 180, 0, 160, -15, float("nan")]
categories = {"nulle": [], "faible": [], "normale": [], "negative a verifier": [], "invalide": []}

# Nous proposons cette structure qui nous permet de repondre avec une complexite O(1) a la question suivante : combien de mois sont nuls
for i,c in enumerate(consommations, start=1):
    if c < 100:
        categories["faible"].append((i, c))
    elif c == 0:
        categories["nulle"].append((i, c))
    elif c >= 100:
        categories["normale"].append((i, c))
    elif c < 0:
        categories["negative a verifier"].append((i, c))
    else:
        categories["invalide"].append((i, c))

print(categories)

print("------------------")
total = 0
for value in categories.values():
    total += len(value)

if total != len(consommations):
    print("Erreur : certaines consommations n'ont pas été catégorisées")
else:
    print("Toutes les consommations ont été catégorisées")

