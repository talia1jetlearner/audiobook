from tkinter import*
from gtts import gTTS
from playsound import playsound

window= Tk()
window.geometry("800x600")
window.title("Audio book")
def sound():
    language= "en"
    t= gTTS(text=enter.get("1.0",END),lang=language,slow=False)
    t.save("audio.mp3")
    playsound("audio.mp3")

title= Label(window,text="Audio book maker",font= "Arial 10")
enter= Text(window)
submit= Button(window,text="Read story",command= sound)
title.place(x=100,y=10)
enter.place(x=80,y=60)
submit.place(x=110,y=500)
window.mainloop()