import speech_recognition as sr
import pyttsx3
from googletrans import Translator
def speak(text, language='en'):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')
    if language == 'en':
        engine.setProperty('voice', voices[0].id)
    else:
        engine.setProperty('voice', voices[1].id)
    engine.say(text)
    engine.runAndWait()
def speech_text():
    recogniser=sr.Recognizer()
    with sr.Microphone() as source:
        print('Please speak now in English:')
        audio=recogniser.listen(source)
    try:
        print('Recognising speech...')
        text=recogniser.recognize_google(audio,language='en-US')
        print(f'You said : "{text}"')
        return text
    except sr.UnknownValueError:
        print('Could not understand audio...')
    except sr.RequestError as e:
        print(f'API error: {e}')
    return ''
def translate_text(text,target_language='es'):
    translator=Translator()
    translation=translator.translate(text, dest=target_language)
    print(f'Translated text: "{translation.text}"')
    return translation.text
def display_language():
    print('A variable translation laguage')
    print('1 --> Hindi = "hi"')
    print('2 --> Tamil = "ta"')
    print('3 --> Telegu = "te"')
    print('4 --> Marathi = "mr"')
    choice=input('Please select target language(1-4):\n')
    dict={
        '1':'hi',
        '2':'ta',
        '3':'te',
        '4':'mr'
    }
    return dict.get(choice,'es')
def main():
    target_language=display_language()
    original_text=speech_text()
    if original_text:
        translated_text=translate_text(original_text,target_language=target_language)
        speak(translated_text,language=target_language)
        print('Translation spoken out')
if __name__=='__main__':
    main()