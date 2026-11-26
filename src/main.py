# Main Game Function

import data.states as state
import ui.menu as menu

def main():
    menu.titlescreen()
    while state.run:
        menu.main_menu()
        while state.options:
            menu.options_menu()
            while state.settings:
                menu.settings_menu()

        while state.play:
            menu.gamescreen()
            while state.game_options:
                menu.game_options_menu()
                while state.settings:
                    menu.settings_menu()

if __name__ == '__main__':
    main()