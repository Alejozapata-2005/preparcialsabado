def clasificar_niver_agua(nivel_promedio):
    if nivel_promedio >0 and nivel_promedio <=250:
        print(f"Nivel de agua muy bajo, porfavor apagar turbinas, el nivel fue:  {nivel_promedio}")
    elif nivel_promedio > 250 and nivel_promedio <= 400:
         print(f"Nivel de agua optimo,  el nivel fue:  {nivel_promedio}")
    elif nivel_promedio > 400:
         print(f"Nivel de agua muy alto, precaucion el nivel fue:  {nivel_promedio}")
     
    else: 
         print("nivel de agua no permitido")