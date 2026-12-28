from pyperclip import copy, paste
from keyboard import add_hotkey, wait, send
from time import sleep
chars_dict = {'q': 'й', 'w': 'ц', 'e': 'у', 'r': 'к', 't': 'е', 'y': 'н', 'u': 'г', 'i': 'ш', 'o': 'щ', 'p': 'з', '[': 'х', ']': 'ъ', 'a': 'ф', 's': 'ы', 'd': 'в', 'f': 'а', 'g': 'п', 'h': 'р', 'j': 'о', 'k': 'л', 'l': 'д', ';': 'ж', "'": 'э', 'z': 'я', 'x': 'ч', 'c': 'с', 'v': 'м', 'b': 'и', 'n': 'т', 'm': 'ь', ',': 'б', '.': 'ю', '{': 'Х', '}': 'Ъ', ':': 'Ж', '"': 'Э', '<': 'Б', '>': 'Ю', '`': 'ё', '~': 'Ё'}
def buffer():
    sleep(0.15)
    last_buffer_text = paste()
    try:
        copy('')
        send('ctrl+c')
        sleep(0.15)
        text = paste()
        if text:
            message = convert_layout(text)
            copy(message)
            send('ctrl+v')
            sleep(0.1)
    finally:
        copy(last_buffer_text)

def convert_layout(text):
    message = ""
    for char in text:
        if char.isupper():
            message += chars_dict.get(char.lower(), char).upper()
        else:
            message += chars_dict.get(char, char)
    return message

assert

add_hotkey('shift+capslock', buffer)
wait()

