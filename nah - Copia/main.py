#Primeiro vamos garantir que o pipenv esteja instalado
#pip install pipenv

#Depois vamos instalar as bibliotecas sounddevice, scipy, numpy, SpeechRecognition usando o pipenv
#pipenv install sounddevice scipy numpy SpeechRecognition

#Ativar o ambiente
#pipenv shell

#Agora é hora de instalar o nosso tradutor
#pipenv install googletrans==4.0.0-rc1

import random
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator


duration = 5  # segundos de gravação
sample_rate = 44100
words_by_level = {
    "facil": ["cat", "dog", "apple", "milk", "sun"],
    "medio": ["house", "school", "friend", "window", "yellow"],
    "dificil": ["technology", "university", "information", "pronunciation", "imagination"]
}
input_level = input("Escolha o nível de dificuldade (facil, medio, dificil): ").lower()
if input_level not in words_by_level:
    print("Nível inválido. Por favor, escolha entre facil, medio ou dificil.")
    exit()
random_word = random.choice(words_by_level[input_level])
print(f"Fale a palavra: {random_word}")
recording = sd.rec(
  int(duration * sample_rate), # o número de amostras a serem registradas
  samplerate=sample_rate,      # taxa de amostras
  channels=1,                  # 1 significa gravação mono
  dtype="int16")               # tipo de dados para as amostras registradas
sd.wait()  # aguardando o término da gravação

wav.write("output.wav", sample_rate, recording)

print("Gravação concluída, estou reconhecendo...")

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio, language="en-US")
    print("Você disse:", text.lower())
    if random_word.lower() == text.lower():
        print("Parabéns! Você pronunciou a palavra corretamente.")
    else:
        print(f"Você pronunciou a palavra incorretamente. A palavra correta era: {random_word}")

except sr.RequestError as e:             # - se não houver conexão com a Internet ou a API estiver indisponível
    print(f"Service error: {e}")