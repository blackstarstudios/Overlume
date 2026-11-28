# Color Palette Testing

import sys
from pathlib import Path

# Adds the project root (parent of 'tests') to sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent))

import src.ui.design.color as color
import src.utils.text_util as tutil

print(f"------------------DEFAULT-------------------------")
print(f"{color.PURPLE}Malgrieve{tutil.RESET} dealt 50 damage to the dragon")
print(f"Shadow Wolf {color.ORANGE}Yuno{tutil.RESET} save you from taking damage")
print(f"{color.LAWN_GREEN}Astarte{tutil.RESET} killed a bandit")
print(f"{color.DEEP_SKY_BLUE}Dame Griselda{tutil.RESET}")
print(f"Raid Leader {color.LIGHT_BLUE}Duke Rhinehart{tutil.RESET} dealt the finishing blow!")
print(f"The {color.RED}Lich King{tutil.RESET} attacked you for 680 magic damage!")
print(f"")
print(f"------------------RED-------------------------")
print(f"{color.RED}Malgrieve{tutil.RESET} dealt 50 damage to the dragon")
print(f"Shadow Wolf {color.ORANGE}Yuno{tutil.RESET} save you from taking damage")
print(f"{color.LAWN_GREEN}Astarte{tutil.RESET} killed a bandit")
print(f"{color.DEEP_SKY_BLUE}Dame Griselda{tutil.RESET}")
print(f"Raid Leader {color.LIGHT_BLUE}Duke Rhinehart{tutil.RESET} dealt the finishing blow!")
print(f"The {color.PURPLE}Lich King{tutil.RESET} attacked you for 680 magic damage!")
print(f"")
print(f"------------------BLUE-------------------------")
print(f"{color.BLUE}Malgrieve{tutil.RESET} dealt 50 damage to the dragon")
print(f"Shadow Wolf {color.ORANGE}Yuno{tutil.RESET} save you from taking damage")
print(f"{color.LAWN_GREEN}Astarte{tutil.RESET} killed a bandit")
print(f"{color.TEAL}Dame Griselda{tutil.RESET}")
print(f"Raid Leader {color.LIGHT_BLUE}Duke Rhinehart{tutil.RESET} dealt the finishing blow!")
print(f"The {color.RED}Lich King{tutil.RESET} attacked you for 680 magic damage!")
print(f"")
print(f"------------------GREEN-------------------------")
print(f"{color.GREEN}Malgrieve{tutil.RESET} dealt 50 damage to the dragon")
print(f"Shadow Wolf {color.ORANGE}Yuno{tutil.RESET} save you from taking damage")
print(f"{color.PURPLE}Astarte{tutil.RESET} killed a bandit")
print(f"{color.DEEP_SKY_BLUE}Dame Griselda{tutil.RESET}")
print(f"Raid Leader {color.LIGHT_BLUE}Duke Rhinehart{tutil.RESET} dealt the finishing blow!")
print(f"The {color.RED}Lich King{tutil.RESET} attacked you for 680 magic damage!")
print(f"")
print(f"------------------YELLOW-------------------------")
print(f"{color.YELLOW}Malgrieve{tutil.RESET} dealt 50 damage to the dragon")
print(f"Shadow Wolf {color.ORANGE}Yuno{tutil.RESET} save you from taking damage")
print(f"{color.LAWN_GREEN}Astarte{tutil.RESET} killed a bandit")
print(f"{color.DEEP_SKY_BLUE}Dame Griselda{tutil.RESET}")
print(f"Raid Leader {color.LIGHT_BLUE}Duke Rhinehart{tutil.RESET} dealt the finishing blow!")
print(f"The {color.RED}Lich King{tutil.RESET} attacked you for 680 magic damage!")
print(f"")
print(f"------------------ORANGE-------------------------")
print(f"{color.ORANGE}Malgrieve{tutil.RESET} dealt 50 damage to the dragon")
print(f"Shadow Wolf {color.YELLOW}Yuno{tutil.RESET} save you from taking damage")
print(f"{color.LAWN_GREEN}Astarte{tutil.RESET} killed a bandit")
print(f"{color.DEEP_SKY_BLUE}Dame Griselda{tutil.RESET}")
print(f"Raid Leader {color.LIGHT_BLUE}Duke Rhinehart{tutil.RESET} dealt the finishing blow!")
print(f"The {color.RED}Lich King{tutil.RESET} attacked you for 680 magic damage!")
print(f"")
print(f"------------------PINK-------------------------")
print(f"{color.PINK}Malgrieve{tutil.RESET} dealt 50 damage to the dragon")
print(f"Shadow Wolf {color.ORANGE}Yuno{tutil.RESET} save you from taking damage")
print(f"{color.LAWN_GREEN}Astarte{tutil.RESET} killed a bandit")
print(f"{color.DEEP_SKY_BLUE}Dame Griselda{tutil.RESET}")
print(f"Raid Leader {color.LIGHT_BLUE}Duke Rhinehart{tutil.RESET} dealt the finishing blow!")
print(f"The {color.RED}Lich King{tutil.RESET} attacked you for 680 magic damage!")
print(f"")

print(f"{color.DARK_VIOLET}CERATOS, THE WORLD EATER{tutil.RESET}")
print(f"")
print(f"Region: {color.SANDY_BROWN}DESERT{tutil.RESET}")
print(f"LUMS: {color.GOLD}3,545{tutil.RESET}")
print(f"")
print(f"HP: {color.INDIAN_RED}100 / 100{tutil.RESET}")
print(f"MP: {color.SKY_BLUE}20 / 50{tutil.RESET}")
print(f"AP: {color.LIGHT_YELLOW}80 / 100{tutil.RESET}")
print(f"SP: {color.LIGHT_GREEN}100 / 150{tutil.RESET}")
print(f"")
print(f"LEVEL: {color.PINK}58{tutil.RESET}")
print(f"XP: {color.PINK}10 / 100{tutil.RESET}")
print(f"REP: {color.PLUM}345{tutil.RESET}")
print(f"")
print(f"STR: {color.RED}1,000{tutil.RESET}")
print(f"DEF: {color.GRAY}569{tutil.RESET}")
print(f"SPD: {color.YELLOW}200{tutil.RESET}")
print(f"AGI: {color.FOREST_GREEN}321{tutil.RESET}")
print(f"PRO: {color.DODGER_BLUE}600{tutil.RESET}")
print(f"MAG: {color.PURPLE}800{tutil.RESET}")
print(f"INT: {color.BLUE}589{tutil.RESET}")
print(f"CHR: {color.SIENNA}158{tutil.RESET}")
print(f"FRT: {color.WHITE_SMOKE}258{tutil.RESET}")
print(f"LUC: {color.LIGHT_GREEN}454{tutil.RESET}")
print(f"")
print(f"Creation Magic {color.AQUA}[U TIER]{tutil.RESET}")
print(f"Hellfire Magic {color.ORANGE_RED}[S+ TIER]{tutil.RESET}")
print(f"Greenfire Magic {color.CHOCOLATE}[S TIER]{tutil.RESET}")
print(f"Azulflame Magic {color.RED}[A TIER]{tutil.RESET}")
print(f"Inferno Magic {color.BLUE}[B TIER]{tutil.RESET}")
print(f"Blaze Magic {color.YELLOW}[C TIER]{tutil.RESET}")
print(f"Fire Magic {color.BROWN}[D TIER]{tutil.RESET}")
print(f"Spark Magic {color.SILVER}[F TIER]{tutil.RESET}")
print(f"")
print(f"Duskblade Twindancers {color.TEAL}[ENCHANTED]{tutil.RESET}")
print(f"Blade of Fallen Tears {color.MEDIUM_SLATE_BLUE}[CURSED]{tutil.RESET}")
print(f"Father Demaine's Honor {color.KHAKI}[BLESSED]{tutil.RESET}")
print(f"You picked up a {tutil.dim("[UNIDENTIFIED]")} from the chest")
print(f"{color.DARK_SLATE_GRAY}Stranger:{tutil.RESET} Head back to the store and I'll bring your reward")
print(f"")
print(f"You dealt {color.CRIMSON}693{tutil.RESET} attack damage to the raider")
print(f"You dealt {color.HOT_PINK}162{tutil.RESET} magic damage to the goblin")
print(f"The knight attacked you for {color.GRAY}93{tutil.RESET} damage!")

'''
IndianRed
LightCoral
Salmon
DarkSalmon
LightSalmon
Crimson
Red
FireBrick
DarkRed
Pink
LightPink
HotPink
DeepPink
MediumVioletRed
PaleVioletRed
LightSalmon
Coral
Tomato
OrangeRed
DarkOrange
Orange
Gold
Yellow
LightYellow
LemonChiffon
LightGoldenrodYellow
PapayaWhip
Moccasin
PeachPuff
PaleGoldenrod
Khaki
DarkKhaki
Lavender
Thistle
Plum
Violet
Orchid
Fuchsia
Magenta
MediumOrchid
MediumPurple
RebeccaPurple
BlueViolet
DarkViolet
DarkOrchid
DarkMagenta
Purple
Indigo
SlateBlue
DarkSlateBlue
MediumSlateBlue
GreenYellow
Chartreuse
LawnGreen
Lime
LimeGreen
PaleGreen
LightGreen
MediumSpringGreen
SpringGreen
MediumSeaGreen
SeaGreen
ForestGreen
Green
DarkGreen
YellowGreen
OliveDrab
Olive
DarkOliveGreen
MediumAquamarine
DarkSeaGreen
LightSeaGreen
DarkCyan
Teal
Aqua
Cyan
LightCyan
PaleTurquoise
Aquamarine
Turquoise
MediumTurquoise
DarkTurquoise
CadetBlue
SteelBlue
LightSteelBlue
PowderBlue
LightBlue
SkyBlue
LightSkyBlue
DeepSkyBlue
DodgerBlue
CornflowerBlue
MediumSlateBlue
RoyalBlue
Blue
MediumBlue
DarkBlue
Navy
MidnightBlue
Cornsilk
BlanchedAlmond
Bisque
NavajoWhite
Wheat
BurlyWood
Tan
RosyBrown
SandyBrown
Goldenrod
DarkGoldenrod
Peru
Chocolate
SaddleBrown
Sienna
Brown
Maroon
White
Snow
HoneyDew
MintCream
Azure
AliceBlue
GhostWhite
WhiteSmoke
SeaShell
Beige
OldLace
FloralWhite
Ivory
AntiqueWhite
Linen
LavenderBlush
MistyRose
Gainsboro
LightGray
Silver
DarkGray
Gray
DimGray
LightSlateGray
SlateGray
DarkSlateGray
Black

Needs Color
--------------
Player - you PURPLE
Tame - animal pets ORANGE
Companion - your followers GREEN
Party - current group BLUE
Raid - large group for large events LIGHT_BLUE
Enemy - RED
boss
Lums - GOLD
hp
mp
ap
sp
xp
level
rep
str
def
spd
agi
pro
mag
intel
char
fort
luck
U
S+
S
A
B
C
D
F
phys atk damage
magic atk damage
armor damage
enchanted
cursed
blessed
unidentified item
stranger
location region



Default Palette (Player: Purple)
Player: Purple
Tame: Orange
Companion: Green
Party: Blue
Raid: Light Blue
Enemy: Red

Palette 1: Player Selection — RED
Player: Red
Tame: Orange
Companion: Green
Party: Blue
Raid: Light Blue
Enemy: Purple (Replaces Red to signify hostiles without confusing enemy text with the player)

Palette 2: Player Selection — BLUE
Player: Blue
Tame: Orange
Companion: Green
Party: Teal / Cyan (Shifts to a distinct cool group tone)
Raid: Ice Blue (Lighter tone matching the new Party color)
Enemy: Red

Palette 3: Player Selection — GREEN
Player: Green
Tame: Orange
Companion: Purple (Takes the default heroic tone so friendly followers stay distinct)
Party: Blue
Raid: Light Blue
Enemy: Red

Palette 4: Player Selection — ORANGE
Player: Orange
Tame: Yellow (Shifts to a warm, utility tone suitable for pets)
Companion: Green
Party: Blue
Raid: Light Blue
Enemy: Red

Palette 5: Player Selection — YELLOW
Player: Yellow
Tame: Orange
Companion: Green
Party: Blue
Raid: Light Blue
Enemy: Red

Palette 6: Player Selection — PINK
Player: Pink
Tame: Orange
Companion: Green
Party: Blue
Raid: Light Blue
Enemy: Red

IndianRed
LightCoral
Salmon
DarkSalmon
LightSalmon
Crimson
Red
FireBrick
DarkRed
Pink
LightPink
HotPink
DeepPink
MediumVioletRed
PaleVioletRed
LightSalmon
Coral
Tomato
OrangeRed
DarkOrange
Orange
Gold
Yellow
LightYellow
LemonChiffon
LightGoldenrodYellow
PapayaWhip
Moccasin
PeachPuff
PaleGoldenrod
Khaki
DarkKhaki
Lavender
Thistle
Plum
Violet
Orchid
Fuchsia
Magenta
MediumOrchid
MediumPurple
RebeccaPurple
BlueViolet
DarkViolet
DarkOrchid
DarkMagenta
Purple
Indigo
SlateBlue
DarkSlateBlue
MediumSlateBlue
GreenYellow
Chartreuse
LawnGreen
Lime
LimeGreen
PaleGreen
LightGreen
MediumSpringGreen
SpringGreen
MediumSeaGreen
SeaGreen
ForestGreen
Green
DarkGreen
YellowGreen
OliveDrab
Olive
DarkOliveGreen
MediumAquamarine
DarkSeaGreen
LightSeaGreen
DarkCyan
Teal
Aqua
Cyan
LightCyan
PaleTurquoise
Aquamarine
Turquoise
MediumTurquoise
DarkTurquoise
CadetBlue
SteelBlue
LightSteelBlue
PowderBlue
LightBlue
SkyBlue
LightSkyBlue
DeepSkyBlue
DodgerBlue
CornflowerBlue
MediumSlateBlue
RoyalBlue
Blue
MediumBlue
DarkBlue
Navy
MidnightBlue
Cornsilk
BlanchedAlmond
Bisque
NavajoWhite
Wheat
BurlyWood
Tan
RosyBrown
SandyBrown
Goldenrod
DarkGoldenrod
Peru
Chocolate
SaddleBrown
Sienna
Brown
Maroon
White
Snow
HoneyDew
MintCream
Azure
AliceBlue
GhostWhite
WhiteSmoke
SeaShell
Beige
OldLace
FloralWhite
Ivory
AntiqueWhite
Linen
LavenderBlush
MistyRose
Gainsboro
LightGray
Silver
DarkGray
Gray
DimGray
LightSlateGray
SlateGray
DarkSlateGray
Black

'''