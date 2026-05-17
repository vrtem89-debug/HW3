from colorama import init, Fore, Back, Style
import colorama

init()

print("Atributtes & methods colorama liblary:\n")
print(dir(colorama))

print("\n" + "=" * 50)

print("Atributtes Fore:\n")
print(dir(Fore))

print("\n" + "=" * 50)

print(Fore.RED + "It`s a red text")
print(Fore.GREEN + "It`s a green text")
print(Fore.BLUE + "It`s a blue text")

print("\n" + "=" * 50)

print(Back.YELLOW + "Text on yellow background")
print(Back.CYAN + "Text on blue background")

print("\n" + "=" * 50)

print(Style.BRIGHT + "Bright text")
print(Style.DIM + "Irregular text")
print(Style.NORMAL + "Regular text")

print("\n" + "=" * 50)

print(Style.RESET_ALL + "Styles cancelled")
