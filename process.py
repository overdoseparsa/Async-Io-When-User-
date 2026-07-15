from tkinter import Tk, Label, Button
import random

import os
class Process:
    def __init__(self):
        self.root = Tk()
        self.root.title("Process with Fun!")
        self.root.geometry("400x300")

        self.click_count = 0

        self.messages = [
            "What's up?! 😄",
            "Don't press me! 😜",
            "Hey, you did it again?!",
            "Do you like this button?",
            "I'm jumping! 🚀",
            "Why are you clicking me? 🤔",
            "Magic button! ✨",
            "Hey, nice click!",
            "Again?! I'm tired! 😅",
            "Awesome! Keep going!"
        ]

        self.label = Label(self.root, text="Hello! Click the button to see what happens 😉", font=("Arial", 12))
        self.label.pack(pady=20)

        self.button = Button(self.root, text="Click me!", command=self.button_click, font=("Arial", 10))
        self.button.place(x=150, y=100, width=100, height=40)

    def button_click(self):
        self.click_count += 1

        new_text = random.choice(self.messages)
        if self.click_count >= 10:
            new_text += " (Total clicks: {})".format(self.click_count)
        self.label.config(text=new_text)

        window_width = 400
        window_height = 300
        button_width = 100
        button_height = 40

        max_x = window_width - button_width
        max_y = window_height - button_height

        if max_x > 0 and max_y > 0:
            new_x = random.randint(0, max_x)
            new_y = random.randint(0, max_y)
            self.button.place(x=new_x, y=new_y)
        else:
            self.button.place(x=150, y=100)

    def run(self):
        self.root.mainloop()

def main():
    print(f'Starting process...PID is {os.getpid()}')
    process = Process()
    process.run()
    print('Closing process')

if __name__ == "__main__":
    main()
