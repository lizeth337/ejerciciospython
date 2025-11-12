#solicitar datos de usuario
nombre=input("¿cual es tu nombr?")
año_nacimiento=int(input("¿en que año naciste?"))

# calcular edad  
año_actual =2025
edad=año_actual-año_nacimiento

#verificar mayoria de edad
es_mayor=edad>=18

# Mostrar resultado por consola

if es_mayor:
    print("eres mayor de edad,")
else:
    print("Eres menor de edad,")