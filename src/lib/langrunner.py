"""
 * Project      : LangRUN
 * File name    : langrunner.py
 * Author       : Zavadzkyi Illia (user14923929)
 * Date created : 10/18/2025
"""

from lib.settings import LANGS
from os import system

def run(language: LANGS, file: str):
    if language == LANGS.PYTHON:
        system(f"python3 {file}")
    elif language == LANGS.JAVASCRIPT:
        system(f"node {file}")
    elif language == LANGS.JAVA:
        cls = file.split('/')[-1].rsplit('.', 1)[0]
        system(f"sudo javac -d /mnt {file} && sudo java -cp /mnt {cls} && sudo rm -f /mnt/{cls}.class")
    elif language == LANGS.C:
        system(f"cd /mnt && sudo gcc -o runnable {file} && ./runnable && sudo rm -rf runnable")
    elif language == LANGS.CPP:
        system(f"cd /mnt && sudo g++ -o runnable {file} && ./runnable && sudo rm -rf runnable")