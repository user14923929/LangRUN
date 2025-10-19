"""
 * Project      : LangRUN
 * File name    : main.py
 * Author       : Zavadzkyi Illia (user14923929)
 * Date created : 10/18/2025
"""

from lib.settings import *
from lib.build import build
from tkinter import Tk, messagebox

try:
    app = Tk()
    app.title(NAME_APP)
    app.geometry(f"{SIZE_WINDOW.WIDTH}x{SIZE_WINDOW.HEIGHT}")
    app.resizable(RESIZABLE, RESIZABLE)

    build(app)

    app.mainloop()
except Exception as e:
    messagebox.showerror("LangRUN Debug Bug Track", "While running software, a critical error occurred in the software.", detail=e)