# System Utilities

import subprocess
import utils.text_util as tutil

def clear():
    subprocess.run('cls', shell = True)

def decision():
    print("")
    x = int(input(f"{tutil.dim("choose an option")} > "))
    return x

def proceed():
    print("")
    input(f"{tutil.dim("enter to continue")} > ")