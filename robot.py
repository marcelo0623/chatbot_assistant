import speech_recognition as sr
import pyttsx3 as ttx
import pywhatkit
import datetime

listener = sr.Recognizer()
engine = ttx.init()
voice = engine.getProperty('voices')
engine.setProperty('voice', 'french')

#Fonction pour parler

def parler(text):
    engine.say(text)
    engine.runAndWait()

def ecouter():
    try:
        with sr.Microphone() as source:
            print("parler...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice, language='fr-FR')
    except:
        pass
    return command

#Ecoute et repond aux commandes

def assistant():
    command = ecouter()
    print(command)
    if 'assistant' in command:
        command = command.replace('assistant', '')
    if 'bonjour' in command:
            parler('Bonjour, comment tu va?')
    elif 'oui je vais et toi' in command:
            parler('Je vais bien, merci de demander, comment puis-je t\'aider aujourd\'hui?')

    elif 'mettez la chanson de' in command:
           chaneur = command.replace('mettez la chanson de', '')
           print('chanteur')
           pywhatkit.playonyt(chaneur)

    elif 'quelle heure est-il' in command:
           heure = datetime.datetime.now().strftime('%H:%M')
           print('il est {heure}')

    elif 'ton nom' in command:
           parler('Mon nom est venus ton Assistant.')

while True:
    assistant()           
           
