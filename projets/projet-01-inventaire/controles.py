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