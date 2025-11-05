import pygame
import numpy as np
import pyaudio
import speech_recognition as sr
import threading
import streamlit as st
import sounddevice as sd

p= pyaudio.PyAudio()
volume= 0.3
fs= 40100
def play_tone( frequency , duration=0.5):
    t= np.linspace(0, duration ,int(fs*duration),False)
    wave = np.sin(frequency * t*2*np.pi)
    audio= (wave*volume *(2**20- 1)).astype(np.int16)

    stream= p.open(format=pyaudio.paInt16,
                   channels=1,rate=fs, output=True)
    stream.write(audio .tobytes())
    stream.stop_stream()
    stream.close()

notes= {
'A':1.00,"B":0.63,"C":297.58,"D":63.66,"E":5.13,"F":129.63,"G":16645.23,"H":309.99,"I":17.00,"J":40.00,"K":460.16,"L":5036.88,"M":623.25,"N":772.32,"O":6222.53,"P":13760.92,"Q":163.33,"R":4533.1476,"S":3322.3,"T":10.20,"U":5.18,"V":30.34,"W":1.03, "X":343.83,"Y":6.33,"Z":10884.55
   }
#keybord mapping
key_map={
     pygame.K_a: "A", pygame.K_b:"B", pygame.K_c:"C",pygame.K_d:"D", pygame.K_e:"E",pygame.K_f:"F", pygame.K_g:"G",pygame.K_h:"H",pygame.K_i:"I",pygame.K_j:"J",pygame.K_k:"K",pygame.K_l:"L",pygame.K_m:"M",pygame.K_n:"N",pygame.K_o:"O",pygame.K_p:"P",pygame.K_q:"Q",pygame.K_r:"R",pygame.K_s:"S",pygame.K_t:"T",pygame.K_u:"U",pygame.K_v:"V",pygame.K_w:"W",pygame.K_x:"X",pygame.K_y:"Y",pygame.K_z:"Z",pygame.K_3:"C#"
}
pygame.init()
# speech recognizer setup
recognizer = sr.Recognizer()
mic = sr.Microphone()
# s=input("your choice speak :- yes or not\n")
def voice_listener():
    
    a=str(input(" speak system need write :speak system on\n"))
    while (a=="speak system on" or a=="on"or a==" on"or a=="speak"):
        try:
            with mic as source:
                print(" Speak something...")
                recognizer.adjust_for_ambient_noise(source)  # background noise handle
                audio = recognizer.listen(source)
                # while (sr.RequestError==True):
                text = recognizer.recognize_google(audio).upper()
                print("You said:", text)
            # har character par loop chalayenge aur tone bajayenge
                for char in text:
                  if char in notes:   # sirf wahi bajega jo notes dict me hoga
                    play_tone(notes[char], 0.3)
        except sr.UnknownValueError:
            print(" Could not understand, try again...")
        except sr.RequestError :
             try:
               text = recognizer.recognize_sphinx(audio).upper()
               print(" please conect internet for best quality  speak !")
               print("You said:", text)
            # har character par loop chalayenge aur tone bajayenge
               for char in text:
                if char in notes:   # sirf wahi bajega jo notes dict me hoga
                    play_tone(notes[char], 0.3)
             except sr.UnknownValueError:
               print("Could not understand, try again... ")
             except Exception as e:
                 print("offline recognizer error:",e)
# background me thread se chalana taki pygame hang na ho
voice_thread = threading.Thread(target=voice_listener, daemon=True)
voice_thread.start()

#pygame window key setup

WIDTH , HEIGHT = 1000,400
screen= pygame.display.set_mode((WIDTH , HEIGHT))
pygame.display.set_caption(" python full piano (white + black keys)")
# colors
WHITE= ( 255, 255,255)
BLACK= (0,0,0)
GRAY = (200,224,220)
# piano key setup
white_keys= ["A","S","C","D","F","G","H","J","K","L","P","O","U","Y","T","R","E","W","Q","M","N","B","V","X","Z"]

black_keys= {"A":"A","S":"S","C":"C","D":"D","F":"F","G":"G","H":"H","J":"J","K":"K","L":"L","P":"P","O":"O","U":"U","Y":"Y","T":"T","R":"R","E":"E","W":"W","Q":"Q","M":"M","N":"N","B":"B","V":"V","C":"C","X":"X","Z":"Z"}
 
key_width= WIDTH//len(white_keys)

white_rects= {}
black_rects= {}
# white_keys posistion
for i , note in enumerate(white_keys):
    rect = pygame.Rect(i*key_width, 50, key_width,200)
    white_rects[note]=rect
    # black key postion
for i , base in black_keys.items():
    idx= white_keys.index(base)
    rect= pygame.Rect(idx *key_width ,30, key_width ,120)
    black_rects[base]=rect

# main loop
running = True
while running:
    screen.fill(GRAY)
    #draw white keys
    for note, rect in white_rects.items():
        pygame.draw.rect(screen,WHITE ,rect)
        pygame.draw.rect(screen,GRAY ,rect, 2)
        font= pygame.font.Font(None ,28)
        text= font.render(note,True, BLACK)
        screen.blit(text,(rect.x + rect.width//3, rect.y + rect.height -30))
    
    # draw black key
    for  note , rect in black_rects.items():
        pygame.draw.rect(screen,BLACK,rect)
        pygame.draw.rect(screen,GRAY ,rect,2)
        font= pygame.font.Font(None, 44)
        text = font.render(note,True ,BLACK )
        screen.blit(text,(rect.x +2 , rect.y +6))
        # screen.blit(text,(rect.x + rect.width//3, rect.y + rect.height -40))

    pygame.display.flip()
    # event handling
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
           running =False
        elif event.type ==pygame.KEYDOWN:
           if  event.key in key_map:
              note= key_map[event.key]
              play_tone(notes[note],0.1)

        # MOUSE CLICK
        elif event.type ==pygame.MOUSEBUTTONDOWN:
            pos= pygame.mouse.get_pos()
            
            for note, rect in black_rects.items():
                if rect.collidepoint(pos):
                    play_tone(notes[note],0.1)

            # withe keys
            for note, rect in white_rects.items():
                if rect.collidepoint(pos):
                    play_tone(notes[note],0.1)
        
pygame.quit()
p.terminate()
