print("Responda as perguntas a seguir com (sim/não)")

PACIENTE_FEBRE = input("O paciente está com febre? (sim/não): ").lower().strip()
if PACIENTE_FEBRE == ("sim"):
    PACIENTE_TOSSE = input("O paciente tem tosse?: ").lower().strip()
    if PACIENTE_TOSSE == ("sim"):
        PACIENTE_FALTAAR = input("O paciente sente falta de ar?: ").lower().strip()
        if PACIENTE_FALTAAR == ("sim"):
            print("Suspeita de pneumonia. Procure um médico imediatamente.")
        elif PACIENTE_FALTAAR == ("não"):
            print("Pode ser uma gripe ou resfriado forte.")
    elif PACIENTE_TOSSE == ("não"):
        MANCHAS = input("O paciente tem manchas vermelhas na pele?: ").lower().strip()
        if MANCHAS == ("sim"):
            print("Suspeita de dengue ou zika. Procure um médico.")
        elif MANCHAS == ("não"):
            print("Febre de causa indeterminada. Monitore.")
elif PACIENTE_FEBRE == ("não"):
    DOR_GARGANTA = input("O paciente tem dor de garganta?: ").lower().strip()
    if DOR_GARGANTA == ("sim"):
        print("Possível infecção de garganta. Monitore.")
    elif DOR_GARGANTA == ("não"):
        print("Sintomas não conclusivos. Continue observando.")
else:
     print("Erro de resposta!")