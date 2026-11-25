def compteurs_manquants(attendus, releves):
    
    """ renvoie l'ensemble des compteurs attendus qui n'ont pas 
   ete releves
   """
    compteurs_attendus = set(attendus)
    compteurs_releves = set(releves)

    return compteurs_attendus.difference(compteurs_releves)

def compteurs_inattendus(attendus, releves):

    """ renvoie l'ensemble des compteurs releves mais n'attend pas attendu 
       """
    compteurs_attendus = set(attendus)
    compteurs_releves = set(releves)

    return compteurs_releves.difference(compteurs_attendus)

def compteurs_en_double(releves):

    """ renvoie l'ensemble des compteurs releves plusieurs fois  
           """
    compteurs_vus = set()
    doublons = set()
    for compteur in releves:
        if compteur in compteurs_vus: 
            doublons.add(compteur)
        else:
            compteurs_vus.add(compteur)
    return doublons

attendus = ["C101", "C102", "C103", "C104", "C105"]
releves = ["C102", "C101", "C104", "C104", "C107", "C104"]

assert compteurs_manquants(attendus,releves) == {"C103", "C105"},"Compteurs_manquants() ne renvoie pas exactement les compteurs manquants" 
assert compteurs_inattendus(attendus,releves) == {"C107"}, "Compteurs_inattendus() ne renvoie pas tous les compteurs inattendus"
assert compteurs_manquants(attendus,attendus) == set(), "Compteurs_manquants() ne renvoie pas un ensemble vide" 
assert compteurs_inattendus(attendus,attendus) == set(), "Compteurs_inattendus() ne renvoie pas un ensemble vide"
assert compteurs_manquants([],[]) == set(), "Compteurs_manquants() renvoie des compteurs pour une tournee qui n'a pas eu lieu"
assert compteurs_en_double(releves) == {"C104"}, "Compteurs_en_double() ne renvoie pas les doublons comme attendus"



print("Tous les tests passent")


