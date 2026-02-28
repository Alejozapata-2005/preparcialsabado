from funcionRegistro import lista

def acceder_plataforma(documento,contraseña,numeroIntentos):
    for intento in range(1,numeroIntentos+1):
        documento_digitado = input("Digita tu documento: ")
        contraseña_digitada = input("contraseña: ")
        if documento_digitado == documento and contraseña_digitada == contraseña:
            print("Bienvenido👍")
            return True
        else: 
             print("upsss...verifica nuevamente✖️")    
    return False         

acceder_plataforma(lista)