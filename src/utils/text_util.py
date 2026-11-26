# Text Utilities

import sys, time, shutil
import utils.system_util as sutil

# Reset code to clear text formatting
RESET: str = "\033[0m"

# Number comma formatter
def numformat(num: int):
    return f"{num:,}"

# Bold the text
def bold(text: str):
    return f"\033[1m{text}{RESET}"

# Dimmed text
def dim(text: str):
    return f"\033[2m{text}{RESET}"

# Italize text
def italics(text: str):
    return f"\033[3m{text}{RESET}"

# Underline text
def underline(text: str):
    return f"\033[4m{text}{RESET}"

# Double underline text
def double_underline(text: str):
    return f"\033[21m{text}{RESET}"

# Highlight text
def highlight(text: str):
    return f"\033[7m{text}{RESET}"

# Hide text
def hidden(text: str):
    return f"\033[8m{text}{RESET}"

# Strikethrough text
def strikethrough(text: str):
    return f"\033[9m{text}{RESET}"

# Dynamically centers text
def centertext(text: str):
    width = shutil.get_terminal_size().columns
    return text.center(width)

# Typewrite text
def typewrite(text: str):
    for character in text:
        sys.stdout.write(character)
        sys.stdout.flush()
        time.sleep(0.05)

# Write story line text quickly
def storywrite(text: str):
    sutil.clear()
    for character in text:
        sys.stdout.write(character)
        sys.stdout.flush()
        time.sleep(0.01)
    sutil.proceed()