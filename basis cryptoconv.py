import requests
import json
from tkinter import *
from tkinter import messagebox as mb

from PyQt5.QtWidgets.QWidget import window



def exchange():

window = Tk()
window.title('CryptoConv')
window.geometry('360x90')

Label(text='Введите код валюты').pack(padx=10,pady=10)

entry = Entry()
entry.pack(padx=10,pady=10)

Button(text='Получить курс обмена к доллару',command=exchange).pack(padx=10,pady=10)

window.mainloop()

