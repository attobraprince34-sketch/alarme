import time 
from datetime import datetime 
import winsound # pour le son sur windows 
import pyttsx3

engine = pyttsx3.init()

def set_alarme():
    # demarer l'heure de l'alarme 
    heure_alarme = input("veillez entrer une heure (HH:MM:SS) : ")
    print(f"alarme reglé pour {heure_alarme}")

    while True:
        # obtenir l'heure actuelle avant l'ehure de l'alarme
        now = datetime.now().strftime("%H:%M:%S")
        if now == heure_alarme :
            engine.say(" il est l'heure ")

            for _ in range(3):
                winsound.Beep(1000, 1000)
            break
        time.sleep(1)
        

set_alarme()

