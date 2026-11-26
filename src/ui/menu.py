# Game Menus

import data.states as state
import utils.system_util as sutil
import ui.design.style as style
import utils.text_util as tutil
from user.player import player

def titlescreen():
    sutil.clear()
    print(tutil.centertext("Overlume"))
    sutil.proceed()

def main_menu():
    sutil.clear()
    style.borderline()
    print("OVERLUME")
    style.deepline()
    print("1. START GAME")
    print("2. LOAD GAME")
    print("3. OPTIONS")
    print("4. OVERLORE")
    print("5. CREDITS")
    style.seperator()
    print("0. QUIT GAME")
    style.borderline()
    x = sutil.decision()

    match x:
        case 0:
            state.run = False
        case 1:
            state.play = True
        case 2:
            load_menu()
        case 3:
            state.options = True
        case 4:
            webscreen()
        case 5:
            creditscreen()
        case _:
            pass

def load_menu():
    sutil.clear()
    style.borderline()
    print("WHAT DO YOU WANT TO LOAD?")
    print(f"Save file 1 -> Last saved on DATE")
    print(f"Save file 2 -> Last saved on DATE")
    print(f"Save file 3 -> Last saved on DATE")
    style.borderline()
    sutil.proceed()

def save_menu():
    sutil.clear()
    style.borderline()
    print("WHERE DO YOU WANT TO SAVE?")
    print(f"Save file 1 -> Last saved on DATE")
    print(f"Save file 2 -> Last saved on DATE")
    print(f"Save file 3 -> Last saved on DATE")
    style.borderline()
    sutil.proceed()

def options_menu():
    sutil.clear()
    style.borderline()
    print("OPTIONS:")
    print("1. SCOREBOARD")
    print("2. SETTINGS")
    style.seperator()
    print("0. BACK TO MAIN MENU")
    style.borderline()
    x = sutil.decision()

    match x:
        case 0:
            state.options = False
        case 1:
            scorescreen()
        case 2:
            state.settings = True
        case _:
            pass

def game_options_menu():
    sutil.clear()
    style.borderline()
    print("OPTIONS:")
    print("1. RESUME GAME")
    print("2. SAVE GAME")
    print("3. LOAD GAME")
    print("4. SCOREBOARD")
    print("5. SETTINGS")
    style.seperator()
    print("0. QUIT GAME")
    style.borderline()
    x = sutil.decision()

    match x:
        case 0:
            state.game_options = False
            state.play = False
        case 1:
            state.game_options = False
        case 2:
            save_menu()
        case 3:
            load_menu()
        case 4:
            scorescreen()
        case 5:
            state.settings = True
        case _:
            pass

def settings_menu():
    sutil.clear()
    style.borderline()
    print("SETTINGS:")
    print("1. GENERAL")
    print("2. AUDIO")
    print("3. CONTROLS")
    print("4. ACCESSIBILITY")
    style.seperator()
    print("0. RETURN TO OPTIONS")
    style.borderline()
    x = sutil.decision()
    sutil.clear()

    match x:
        case 0:
            state.settings = False
        case 1:
            print("GENERAL SETTINGS")
            sutil.proceed()
        case 2:
            print("AUDIO SETTINGS")
            sutil.proceed()
        case 3:
            print("CONTROLS SETTINGS")
            sutil.proceed()
        case 4:
            print("ACCESSIBILITY SETTINGS")
            sutil.proceed()
        case _:
            pass

def scorescreen():
    sutil.clear()
    style.borderline()
    print("SCOREBOARD:")
    print(f"CURENT SCORE --> {player.score} PTS")
    print("BEST SCORE --> 4324923434 PTS")
    style.borderline()
    sutil.proceed()

def webscreen():
    sutil.clear()
    style.borderline()
    print("You can find the game's website by navigating to https://blackstarstudios.github.io/overlore/ ")
    style.borderline()
    sutil.proceed()

def creditscreen():
    sutil.clear()
    style.borderline()
    print("CREDITS:")
    print("HEAD DEVELOPER --> Malgrieve")
    print("DEVELOPERS --> ")
    print("CONTRIBUTORS --> ")
    print("SUPPORTERS --> ")
    style.borderline()
    sutil.proceed()

def gamescreen():
    sutil.clear()
    style.borderline()
    print(f"LOCATION: STARTING PLAINS | ({player.x}, {player.y})")
    print(f"TIME: 8:00 AM")
    style.sectionline()
    print(f"NAME: {player.name}, {player.titles[0]}")
    print("100 / 100 HP")
    print("STAT 50 / 50 MP")
    print("STAT 50 / 50 AP")
    print("STAT 50 / 50 SP")
    print(f"PRIMARY: {player.primary}")
    print(f"LUMS: {player.lums}")
    style.sectionline()
    print("1. NORTH")
    print("2. WEST")
    print("3. EAST")
    print("4. SOUTH")
    print("5. IVENTORY")
    print("6. OPEN STATUS")
    style.seperator()
    print("0. PAUSE GAME")
    style.borderline()
    x = sutil.decision()

    match x:
        case 0:
            state.game_options = True
        case 1:
            pass
        case _:
            pass

def deathscreen():
    sutil.clear()
    style.borderline()
    print("YOU DIED")
    style.borderline()
    sutil.proceed()