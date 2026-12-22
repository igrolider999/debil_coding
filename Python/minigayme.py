import time
from os import system
from pynput.keyboard import Key, Listener
from random import randint
from threading import Thread
from effects import *

cls()

def printat(x, y, text):
    print(f"\033[{y};{x}H{text}", end='', flush=True)

    

red = "\033[31m"
green = "\033[32m"
yellow = "\033[33m"
reset = "\033[0m"
down = "\033[1B"

num=0
length = randint(10, 30)
target=randint(1, length)

running = True

def on_press(key):
    if key == Key.esc:
        global running
        running = False
        return False

    char = getattr(key, "char", None)
    if char and char.lower() == "x":
        if num == target:
            cls()
            print(down, 'u won now gtfo here\n')
            running = False
        else:
            red_flash()
            

def bar():

    for i in range(length+1):
        if i == target:
            printat(i, 5, green + "#" + reset)
        else:
            printat(i, 5, "#")


listener = Listener(on_press=on_press)
listener.start()

while running:
    num += 1
    time.sleep(0.07)
    bar()
    printat(num, 5, yellow + "X" + reset)
    if num >= length:
        num=0
