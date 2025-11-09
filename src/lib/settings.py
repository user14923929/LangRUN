"""
 * Project      : LangRUN
 * File name    : settings.py
 * Author       : Zavadzkyi Illia (user14923929)
 * Date created : 10/18/2025
"""

from enum import Enum

RESIZABLE = False
VERSION = 1.1
NAME_APP = f"LangRUN v{VERSION}"

class SIZE_WINDOW:
    WIDTH = 1000
    HEIGHT = 800

class LANGS(Enum):
    PYTHON = 0
    JAVASCRIPT = 1
    JAVA = 2
    C = 3
    CPP = 4