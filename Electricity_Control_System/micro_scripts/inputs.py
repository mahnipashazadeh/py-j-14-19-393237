






def gereftane_adade_sahih(payam, hadaghal=0):
    while True:
        voroodi = input(payam).strip()

        if voroodi.isdigit():
            adad = int(voroodi)
            if adad >= hadaghal:
                return adad

        print(f"Lotfan yek adade sahih va bozorgtar ya mosavi {hadaghal} vared konid.")
