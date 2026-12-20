



from micro_scripts.questions import gereftane_soalat
from micro_scripts.inputs import gereftane_javab
from micro_scripts.scoring import mohasebe_nomre, tashkhise_vaziat
from micro_scripts.result import namayeshe_natije


def ejraye_azmoon(etelaat):
    soalat = gereftane_soalat()
    javabha = []

    print("\nAzmoon shoroo shod. Baraye har soal yeki az gozine haye A ta D ra vared konid.")

    for shomare in range(len(soalat)):
        soal = soalat[shomare]

        print(f"\nSoal {shomare + 1} az {len(soalat)}:")
        print(soal["matn"])

        for gozine in soal["gozineha"]:
            print(gozine)

        javab = gereftane_javab(shomare + 1)
        javabha.append(javab)

    nomre, tedade_sahihe, tedade_ghalate = mohasebe_nomre(
        soalat, javabha)

    etelaat["shoroo_shode"] = True
    etelaat["tamam_shode"] = True
    etelaat["javabha"] = javabha
    etelaat["nomre"] = nomre
    etelaat["tedade_sahihe"] = tedade_sahihe
    etelaat["tedade_ghalate"] = tedade_ghalate
    etelaat["natije"] = tashkhise_vaziat(nomre)

    print("\nAzmoon be payan resid.")
    namayeshe_natije(etelaat)
