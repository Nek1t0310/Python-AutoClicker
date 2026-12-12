import tkinter as tk

CTRL_MASK = 0x0004
KEY_Z = 90

class EntryUndo:
    def __init__(self, entry_widget: tk.Entry, max_history: int = 50):
        self.entry = entry_widget
        self.max_history = max_history

        # инициализация стека текущим текстом из поля(то что есть уже)
        self.history = [self.entry.get()]

        # отслеживание изменений
        self.entry.bind("<KeyRelease>", self.on_key_release, add="+")
        self.entry.bind("<<Paste>>", self.save_state, add="+")
        self.entry.bind("<<Cut>>", self.save_state, add="+")
        self.entry.bind("<<Undo>>", self.on_undo)

    def on_key_release(self, event):
        if (event.state & CTRL_MASK) and event.keycode == KEY_Z:
            return
        self.save_state()

    def save_state(self, event=None):
        current_text = self.entry.get()
        if not self.history or current_text != self.history[-1]:
            self.history.append(current_text)
            if len(self.history) > self.max_history:
                self.history.pop(0)

    def on_undo(self, event=None):
        self.undo()
        return "break"

    def undo(self):
        if len(self.history) > 1:
            self.history.pop()
            previous_text = self.history[-1]
            self.entry.delete(0, tk.END)
            self.entry.insert(0, previous_text)

    def reset_history(self):
        self.history = [self.entry.get()]