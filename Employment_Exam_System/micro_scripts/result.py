






def namayeshe_natije(etelaat):
    if not etelaat["tamam_shode"]:
        print("Natije mojoodi nist. Aval azmoon ra tamam konid.")
        return

    print("\n***** Natije Azmoon ******")
    print(f"Nomre nahayi: {etelaat['nomre']} az 30")
    print(f"Tedad javabe sahih: {etelaat['tedade_sahihe']}")
    print(f"Tedad javabe ghalat: {etelaat['tedade_ghalate']}")
    print(f"Vaziat: {etelaat['natije']}")
    print("**"*40)
