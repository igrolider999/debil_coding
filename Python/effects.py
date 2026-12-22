from time import sleep as s
from os import system
from shutil import get_terminal_size as gts
def cls():system('cls')
def printat(x, y, text):print(f"\033[{y};{x}H{text}", end='', flush=True)
def use(x): print(x, end='', flush=True)

width, height = gts()

red_back = "\033[41m"
hide_cursor = "\033[?25l"
show_cursor = "\033[?25h"
reset = "\033[0m"

def red_flash():
    print(red_back + " " * width*height + reset, end='', flush=True)
    print("\033[1;1H" + " " * width, end='', flush=True)
    s(0.2)
    cls()
