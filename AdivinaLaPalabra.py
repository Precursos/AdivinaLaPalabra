import random

#Se definen las palabras para el juego
banco_palabras = ['tutorial', 'tarea', 'perro', 'peligro', 'examen']
palabra = random.choice(banco_palabras)

#Multiplicamos los guiones bajos por la longitud de la palabra
adivinarPalabra = ['_'] * len(palabra)

#bucle del juego
# .lower() convierte todas las palabras en minusculas y se aplica fuera del parentesis para afectar el input.
intentos = 10

while intentos > 0:
    print('\nPalabra actual: ' + ' '.join(adivinarPalabra))

    letras = input('Adivina la palabra: ').lower()

    if letras in palabra:
        for i in range(len(palabra)):
            if palabra[i] == letras:
                adivinarPalabra[i] = letras
    
        print('¡Adivinaste!')
    
    else:
            intentos -= 1
            print('Palabra incorrecta te quedan: ' + str(intentos) + ' intentos')
    if '_' not in adivinarPalabra:
        print('¡FELICIDADES HAS GANADO!' + palabra)
        input("Presiona Enter para salir...")
        break