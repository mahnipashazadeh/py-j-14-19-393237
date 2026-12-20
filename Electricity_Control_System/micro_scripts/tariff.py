




def gheymate_vahed(masraf):
    if masraf < 100:
        return 500
    elif masraf <= 300:
        return 1000
    else:
        return 1500


def mohasebe_hazine_mah(masraf):
    gheymat = gheymate_vahed(masraf)
    hazine = masraf * gheymat
    return gheymat, hazine


def namaye_vaziate_masraf(masraf):
    if masraf < 100:
        return "Masrafe kam"
    elif masraf <= 300:
        return "Masrafe motadel"
    else:
        return "Masrafe ziad"
