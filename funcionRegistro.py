def Crear_lista_empleados(cantidad_empleados):
 empleados=[]

 for _ in range(cantidad_empleados):
    empleado={}
    empleado["id"]=input("id: ")
    empleado["nombre"]=input("nombre: ")
    empleado["documento_digitado"]=input("documento: ")
    empleado["contraseña"]=input("contraseña : ")
    empleados.append(empleado)
 return empleados

lista = Crear_lista_empleados(1)
