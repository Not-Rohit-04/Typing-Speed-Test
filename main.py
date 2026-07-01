from tkinter import Tk
from tkinter import *
from data import paragraphs
import random


class Typingspeedapp:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Test")
        self.root.minsize(500, 300)
        self.root.config(bg="#F5CBCB")
        self.root.config(padx=20, pady=20)
        self.timer_running = False
        self.time_left = 60

        # widgets
        self.title = Label(self.root, text="Type-Speed", bg="#F5CBCB")
        self.title.grid(row=0, column=1, padx=20, pady=20)

        self.timer_label = Label(self.root, text="Timer:- 01:00", bg="#F5CBCB")
        self.timer_label.grid(row=1, column=0, padx=20, pady=20)

        self.wpm_label = Label(self.root, text="WPM:- 0", bg="#F5CBCB")
        self.wpm_label.grid(row=1, column=2, padx=20, pady=20)

        self.container_paragraph = Frame(self.root, width=300, height=200)
        self.container_paragraph.grid(row=2, column=1)

        self.container_paragraph.pack_propagate(False)
        self.container_paragraph.grid_propagate(False)

        self.paragraph_to_type = Label(
            self.container_paragraph, text="Click start to Begin"
        )
        self.paragraph_to_type.config(fg="black", wraplength=300, justify="center")
        self.paragraph_to_type.pack(expand=True, fill="both")

        self.user_input_label = Label(self.root, text="Type Here", bg="#F5CBCB")
        self.user_input_label.grid(row=3, column=1, padx=20, pady=20)

        self.user_input = Text(width=38, height=2)
        self.user_input.bind(sequence="<KeyPress>", func=self.start_timer)
        self.user_input.config(state="disable")
        self.user_input.grid(row=4, column=1)

        self.accuracy_label = Label(self.root, text="Accuracy:- 0 %", bg="#F5CBCB")
        self.accuracy_label.grid(row=5, column=1, padx=20, pady=20)

        self.start_button = Button(
            self.root, text="Start", width=12, command=self.random_paragraph
        )
        self.start_button.grid(row=6, column=0, padx=20, pady=20)

        self.restart_button = Button(
            self.root, text="Restart", width=12, command=self.restart
        )
        self.restart_button.grid(row=6, column=2, padx=20, pady=20)

    def random_paragraph(self):
        self.current_para = random.choice(paragraphs)
        self.paragraph_to_type.config(text=self.current_para)
        self.user_input.config(state="normal")
        self.user_input.delete(1.0, END)
        self.user_input.focus_set()

    def start_timer(self, event):
        if not self.timer_running:
            self.start_button.config(state="disable")
            self.timer_running = True
            self.update_timer()
        else:
            return

    def update_timer(self):

        self.timer_label.config(text=f"Timer:- 00:{self.time_left:02}")

        if self.time_left == 0:
            self.timer_running = False
            self.user_input.unbind(sequence="<KeyPress>")
            self.compare_character()
            return

        self.time_left -= 1
        self.root.after(1000, self.update_timer)

    def compare_character(self):
        self.user_input.config(state="disabled")
        user_input = self.user_input.get("1.0", "end-1c")
        expected = self.current_para
        typed = user_input
        self.correct_character = 0
        for expected_char, typed_char in zip(expected, typed):
            if expected_char == typed_char:
                self.correct_character += 1
        self.calculate_accuracy()
        self.calculate_wpm()

    def calculate_accuracy(self):
        if len(self.current_para) == 0:
            accuracy = 0
        else:
            accuracy = round((self.correct_character / len(self.current_para)) * 100, 2)
            self.accuracy_label.config(text=f"Accuracy:- {accuracy} %")

    def calculate_wpm(self):
        wpm = round(self.correct_character / 5, 2)
        self.wpm_label.config(text=f"WPM:- {wpm}")

    def restart(self):

        self.time_left = 60
        self.timer_running = False
        self.correct_character = 0

        self.timer_label.config(text="Timer:- 01:00")
        self.wpm_label.config(text="WPM:- 0")
        self.accuracy_label.config(text="Accuracy:- 0 %")

        self.paragraph_to_type.config(text="Click Start to Begin")

        self.start_button.config(state="normal")

        self.user_input.config(state="normal")
        self.user_input.delete(1.0, END)
        self.user_input.config(state="disabled")

        self.user_input.bind("<KeyPress>", self.start_timer)



if __name__ == "__main__":
    root = Tk()
    obj = Typingspeedapp(root)
    root.mainloop()
