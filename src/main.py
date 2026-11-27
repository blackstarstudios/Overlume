# Main Game Function

import data.states as state
import ui.menu as menu

def main():
    menu.titlescreen()
    while state.run:
        menu.main_menu()
        while state.options:
            menu.options_menu(1)
            while state.settings:
                menu.settings_menu()

        while state.play:
            menu.gamescreen()
            while state.options:
                menu.options_menu(2)
                while state.settings:
                    menu.settings_menu()

if __name__ == '__main__':
    main()