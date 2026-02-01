print("Bienvenido al convensor de millas a kilometros")

print("Escribe un numero de millas")
millas = input() #string

print("tipo de  datos de millas", type(millas))
#Convertir  de string a numero
millas = float (millas)
print("Tipo de dato de millas",  type(millas))

# 1 milla = 1.609 kms
kilometros  = millas * 1.609

print("Millas ingresadas:", millas)
print("kilometros:", kilometros)