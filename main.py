import tkinter as tk
from ui.app_tkinter import AplicacionGaraje


def main():
    root = tk.Tk()
    app = AplicacionGaraje(root)
    root.mainloop()


if __name__ == "__main__":
    main()