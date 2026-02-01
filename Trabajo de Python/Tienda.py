import time
import os


os.system("cls" if os.name == "nt" else "clear")

print("=====================================")
print("======== 🐾 TIENDA DE MASCOTAS 🐾 ========")
print("=====================================\n")
time.sleep(0.5)

print("Bienvenido(a) a nuestra tienda virtual.\n")


num_perros = 10
num_gatos = 8
num_pajaros = 25

animales_totales = num_perros + num_gatos + num_pajaros


nombre = input("Por favor ingresa tu nombre: ").strip()
apellido = input("Por favor ingresa tu apellido: ").strip()

nombre_completo = nombre + " " + apellido


os.system("cls" if os.name == "nt" else "clear")

print("=====================================")
print("=======  TIENDA DE MASCOTAS  =======")
print("=====================================\n")

print("Gracias por visitarnos,", nombre_completo)
print("Aquí podrás encontrar tus compañeros ideales.\n")

print("📦 Inventario actual:")
print(f"    Perros     : {num_perros}")
print(f"    Gatos      : {num_gatos}")
print(f"    Pájaros    : {num_pajaros}")
print(f"\nTotal de animales disponibles: {animales_totales}\n")


print("¿Qué deseas hacer?\n")
print("1. Ver información de adopción")
print("2. Ver precios")
print("3. Salir\n")

opcion = input("Selecciona una opción (1-3): ")

os.system("cls" if os.name == "nt" else "clear")

if opcion == "1":
    print("===== Información de Adopción =====\n")
    print("• Todas las mascotas están vacunadas.")
    print("• Se entregan con certificado de salud.")
    print("• Adopción responsable: se realiza una entrevista breve.\n")

elif opcion == "2":
    print("========== Precios aproximados ==========\n")
    print(" Perros : S/ 150")
    print(" Gatos  : S/ 80")
    print(" Pájaros: S/ 30\n")

elif opcion == "3":
    print("Gracias por visitar la Tienda de Mascotas 🐾")
    print("¡Te esperamos pronto!\n")

else:
    print("Opción no válida. Inténtalo nuevamente.\n")