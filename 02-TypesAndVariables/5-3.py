###
# A program that calculates the volume
# and surface area of a cuboid with sides a, b, and c.
# Read the dimensions of the cuboid from the keyboard.
#

# Pobieramy dane z klawiatury i od razu zamieniamy tekst (str) na liczby całkowite (int)
a = int(input('a='))
b = int(input('b='))
c = int(input('c='))

# Obliczamy objętość (volume) oraz pole powierzchni całkowitej (surface area)
volume = a * b * c
surface_area = 2 * (a * b + b * c + a * c)

# Wyświetlamy wyniki na ekranie
print(f'Volume: {volume}')
print(f'Surface area: {surface_area}')


print(f"voulme is {volume}")