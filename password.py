# ===============================
# GENERADOR DE CONTRASEÑAS
# ===============================
longitud = int(input("¿Cuántos caracteres quieres?: "))
import random


# Caracteres disponibles
letras = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numeros = "0123456789"
simbolos = "!@#$%&*"

# Unimos todos los caracteres
todos = letras + numeros + simbolos

# Generar contraseña de longitud fija
longitud = longitud

password = ""

for i in range(longitud):
    password += random.choice(todos)

print("Contraseña generada:", password)