import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator


#configuracion
duration = 5
sample_rate = 44100

print('idiomas resgistrados: inglés, español, alemán, rumano, ruso, portugués, indonesio, polaco, italiano, turco')
idioma_dec= input('¿En qué idioma quieres hablar?')
idioma_tra= input('¿A qué idioma quieres traducir?')

dic_idiomas={
    'español': 'es',
    'inglés' : 'en',
    'alemán' : 'de',
    'rumano' : 'ro',
    'ruso' : 'ru',
    'portugués' : 'pt',
    'indonesio' : 'id',
    'polaco' : 'pl',
    'italiano': 'it',
    'turco': 'tr'
}

leng_og= dic_idiomas[idioma_dec]
leng_tr= dic_idiomas[idioma_tra]

print('🔥Hable ahora (en rumano)...')
recording = sd.rec(int(duration * sample_rate), samplerate= sample_rate, channels = 1, dtype= 'int16')
sd.wait()
wav.write('output.wav', sample_rate, recording)

print('Grabación completada, 👀 analizando...')

recognizer= sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio, language= leng_og)
    print("Resultado:", text)

    #traduccion
    translator = Translator()
    translated = translator.translate(text, dest= leng_tr)  # el 'en' aquí es un código para Inglés
    print("🌍 Traducción del rumano al español:", translated.text)

except:
    print('No se pudo reconocer el audio o ha habido un error en el servicio')


