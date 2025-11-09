"""
 * Project      : LangRUN
 * File name    : build.py
 * Author       : Zavadzkyi Illia (user14923929)
 * Date created : 10/18/2025
"""

from lib.settings import *
from lib.langrunner import run
from tkinter import *
from tkinter import filedialog
from getpass import getuser

def build(master: Misc):
    header = Label(master, text=f"\n{NAME_APP}\n", font=("Ubuntu", 20, "bold"))
    inputFile = Entry(master)
    browse_button = Button(master, text="Browse")
    runButton = Button(master, text="Run")

    inputFile.insert(0, f"/home/{getuser()}/")

    def select_file():
        path = filedialog.askopenfilename(
            initialdir=f"/home/{getuser()}/",
            title="Select file",
            filetypes=[("Python files", "*.py"), ("JavaScript files", "*.js"), ("Java files", "*.java"), ("C files", "*.c"), ("C++", "*.cpp")]
        )
        if path:
            inputFile.delete(0, END)
            inputFile.insert(0, path)

    def RUN():
        filename = inputFile.get().strip()
        if filename.lower().endswith(".py"):
            run(LANGS.PYTHON, filename)
        elif filename.lower().endswith(".js"):
            run(LANGS.JAVASCRIPT, filename)
        elif filename.lower().endswith(".java"):
            run(LANGS.JAVA, filename)
        elif filename.lower().endswith(".c"):
            run(LANGS.C, filename)
        elif filename.lower().endswith(".cpp"):
            run(LANGS.CPP, filename)
        else:
            print("Unknown file type:", filename)

    header.pack()
    inputFile.pack()
    browse_button.config(command=select_file)
    browse_button.pack()
    runButton.config(command=RUN)
    runButton.pack()