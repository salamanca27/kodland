import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
import random
import difflib
import time

duration = 5
sample_rate = 44100

palabras = {
    "facil": [
        ("casa", "house"),
        ("pato", "duck"),
        ("perro", "dog"),
        ("gato", "cat"),
        ("mesa", "table"),
        ("agua", "water")
    ],
    "medio": [
        ("ABRIR LA PUERTA", "open the door"),
        ("CERRAR LA PUERTA", "close the door"),
        ("ENCENDER LA LUZ", "turn on the light"),
        ("APAGAR LA LUZ", "turn off the light"),
        ("LAVAR LAS MANOS", "wash your hands"),
        ("CEPILLAR LOS DIENTES", "brush your teeth"),
        ("COMER UNA MANZANA", "eat an apple"),
        ("BEBER AGUA", "drink water"),
        ("LEER UN LIBRO", "read a book"),
        ("ESCRIBIR UNA CARTA", "write a letter")
    ],
    "dificil": [
        ("recuerda las tareas", "remember the homework"),
        ("reencontrémonos en el parque", "let's meet again at the park"),
        ("no olvides estudiar para el examen", "don't forget to study for the exam"),
        ("mañana iremos al colegio temprano", "tomorrow we will go to school early"),
        ("puedes ayudarme con este problema", "can you help me with this problem"),
        ("voy a terminar mi trabajo hoy", "i am going to finish my work today")
    ]
}

print("🎮 JUEGO DE VOZ")
print("1. Fácil (7 intentos)")
print("2. Medio (ACCIONES) (5 intentos)")
print("3. Difícil (FRASES) (3 intentos)")

op = input("👉 Elige dificultad: ").strip().lower()

if op == "1" or op == "facil":
    nivel = "facil"
    intentos = 7
elif op == "2" or op == "medio":
    nivel = "medio"
    intentos = 5
elif op == "3" or op == "dificil":
    nivel = "dificil"
    intentos = 3
else:
    nivel = "facil"
    intentos = 7

puntos = 0

lista = list(palabras[nivel])
random.shuffle(lista)
i = 0

print("\n🎯 Nivel:", nivel.upper())
print("🚀 Empieza el juego\n")

while intentos > 0:
    if i >= len(lista):
        random.shuffle(lista)
        i = 0

    palabra, correcta = lista[i]
    i += 1

    if nivel == "medio":
        print("🎬 ACCIÓN:", palabra)
    elif nivel == "dificil":
        print("🧠 FRASE:", palabra)
    else:
        print("📝 Traduce:", palabra)

    # 🔥 PAUSA + CONTROL CON ENTER
    input("\n⏸️ Presiona ENTER cuando estés listo para hablar...")

    print("🎤 Prepárate...")
    time.sleep(1)
    print("🎙️ Grabando en 3...")
    time.sleep(1)
    print("2...")
    time.sleep(1)
    print("1...")
    time.sleep(1)

    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("audio.wav", sample_rate, recording)

    print("🧠 Reconociendo...")

    recognizer = sr.Recognizer()
    with sr.AudioFile("audio.wav") as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="en-US")
        print("🔊 Dijiste:", text)

        usuario = text.lower().strip()

        if nivel == "facil":
            correcto = correcta in usuario
        elif nivel == "medio":
            palabras_clave = correcta.split()
            correcto = all(p in usuario for p in palabras_clave)
        else:
            sim = difflib.SequenceMatcher(None, correcta, usuario).ratio()
            correcto = sim > 0.6

        if correcto:
            print("✅ Correcto!")
            puntos += 1
        else:
            print("❌ Incorrecto. Era:", correcta)

    except:
        print("😕 No se entendió la voz.")

    finally:
        intentos -= 1
        print("❤️ Intentos:", intentos)
        print("⭐ Puntos:", puntos)
        print("-" * 30)

print("\n🏁 FIN DEL JUEGO")
print("🎯 Puntaje final:", puntos)