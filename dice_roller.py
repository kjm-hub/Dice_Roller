import random
import tkinter as tk

window = tk.Tk()
window.geometry("300x600")
window.title("Dice Roller")

d = 0
roll = 0

def dice_roller(d):
    roll = random.randint(1, d)
    label.config(text=roll)
    return roll


button = tk.Button(window, text="d2", command=lambda: dice_roller(2))
button.pack()

button = tk.Button(window, text="d4", command=lambda: dice_roller(4))
button.pack()

button = tk.Button(window, text="d6", command=lambda: dice_roller(6))
button.pack()

button = tk.Button(window, text="d8", command=lambda: dice_roller(8))
button.pack()

button = tk.Button(window, text="d10", command=lambda: dice_roller(10))
button.pack()

button = tk.Button(window, text="d12", command=lambda: dice_roller(12))
button.pack()

button = tk.Button(window, text="d20", command=lambda: dice_roller(20))
button.pack()

button = tk.Button(window, text="d100", command=lambda: dice_roller(100))
button.pack()

label = tk.Label(window, text=roll, font=("Arial", 24))
label.pack()


window.mainloop()

