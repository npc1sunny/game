import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

def trans_recording(lang):
    duration = 5 # секунды записи
    sample_rate = 44100

    print("Говори...")
    recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate, # частота дискретизации
    channels=1, # 1 — это моно
    dtype="int16") # формат аудиоданных
    sd.wait() # ждём завершения записи
    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, теперь распознаём...")
    recognizer = sr.Recognizer()
    with sr.AudioFile("output.wav") as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language=lang)
    except sr.UnknownValueError: # - если Google не понял речь (шум, молчание)
        text = "Не удалось распознать речь."
    except sr.RequestError as e: # - если нет интернета или API недоступен
        text = f"Ошибка сервиса: {e}"
    return text


def translate(text, lang):
    translator = Translator()
    translated = translator.translate(text, dest=lang) # здесь 'en' — это английский
    return translated.text

points = 0
hp = 3
words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]}

while True:
    free_list = 0
    for i in words_by_level:
        if words_by_level[i] == []:
            free_list += 1
    if free_list == 3:
        print("WINNER")
        break
    if hp <= 0:
        print("LOSER")
        break

    level = input("Уровень: ").lower()
    while level not in words_by_level:
        print("Такого уровня нет")
        level = input("Уровень: ").lower()
    words = words_by_level[level]
    if words != []:
        for w in words:
            print(w)
            time.sleep(2)
            speak_word = translate(trans_recording("en-EN"), "ru").lower()
            if speak_word == w:
                words_by_level[level].remove(w)
                count += 1
                print("True")
            else:
                hp -= 1
                print("False")
            if hp <= 0:
                break
    else:
        print("ЭТОТ УРОВЕНЬ ПРОЙДЕН")

print(count)
    