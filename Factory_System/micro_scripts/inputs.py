




def gereftane_adad(payam):
    while True:
        voroodi = input(payam)
        if voroodi.isdigit():
            adad = int(voroodi)
            if adad > 0:
                return adad
        print("Khat: Lotfan yek adad sahih va bozorgtar az sefr vared koni")


def gereftane_entekhab(payam):
    return input(payam).strip()
