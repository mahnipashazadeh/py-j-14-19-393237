



def mohasebe_nomre(soalat, javabha):
    nomre = 0
    tedade_sahihe = 0
    tedade_ghalate = 0

    for shomare in range(len(soalat)):
        if javabha[shomare] == soalat[shomare]["javabe_sahih"]:
            nomre += 2
            tedade_sahihe += 1
        else:
            nomre -= 1
            tedade_ghalate += 1

    return nomre, tedade_sahihe, tedade_ghalate


def tashkhise_vaziat(nomre):
    if nomre > 20:
        return "Ghabool"
    elif 15 <= nomre <= 20:
        return "Niazmand be barrasi"
    else:
        return "Mardood"
