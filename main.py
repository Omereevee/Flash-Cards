from tkinter import *
import random
import pandas

BACKGROUND_COLOR = "#B1DDC6"
df = pandas.read_csv("data/malayalam_words.csv")
DATA = df.to_dict(orient="records")
WORD_ON = 0

random.shuffle(DATA)

# -------------------------------------------------- #
#                      FUNCTIONS                     #
# -------------------------------------------------- #

def flash():
    window.after(5000, flip_card)

def flip_card():
    flash_card.itemconfig(background1, image=back_card_img)
    flash_card.itemconfig(word, text=DATA[WORD_ON]["English"])
    flash_card.itemconfig(language, text="English")

def next_word():
    global WORD_ON

    if len(DATA) == 0:
        flash_card.itemconfig(background1, image=front_card_img)
        flash_card.itemconfig(word, text="DONE!")
        flash_card.itemconfig(language, text="")
        return

    if WORD_ON >= len(DATA):
        WORD_ON = 0

    flash_card.itemconfig(background1, image=front_card_img)
    flash_card.itemconfig(language, text="Malayalam")
    flash_card.itemconfig(word, text=DATA[WORD_ON]["Malayalam"])

    flash()

def yes_pressed():
    global WORD_ON

    DATA.pop(WORD_ON)

    if WORD_ON >= len(DATA):
        WORD_ON = 0

    next_word()

def no_pressed():
    global WORD_ON

    DATA.append(DATA[WORD_ON])
    DATA.pop(WORD_ON)

    if WORD_ON >= len(DATA):
        WORD_ON = 0

    next_word()

# -------------------------------------------------- #
#                         UI                         #
# -------------------------------------------------- #

window = Tk()
window.title("Flash Cards")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

front_card_img = PhotoImage(file="images/card_front.png")
back_card_img = PhotoImage(file="images/card_back.png")

yes_img = PhotoImage(file="images/right.png")
no_img = PhotoImage(file="images/wrong.png")

flash_card = Canvas(width=800, height=526, highlightthickness=0, background=BACKGROUND_COLOR)

background1 = flash_card.create_image(800/2, 263, image=front_card_img)
language = flash_card.create_text(800/2, 150, text="Malayalam", font=("Ariel", 30, "italic"), fill="black")
word = flash_card.create_text(400, 263, text=DATA[WORD_ON]["Malayalam"], font=("Ariel", 60, "bold"), fill="black")

yes_button = Button(image=yes_img, highlightthickness=0, borderwidth=0, command=yes_pressed)
no_button = Button(image=no_img, highlightthickness=0, borderwidth=0, command=no_pressed)

flash_card.grid(row=1, column=1, columnspan=2)
no_button.grid(row=2, column=1)
yes_button.grid(row=2, column=2)

flash()

window.mainloop()
