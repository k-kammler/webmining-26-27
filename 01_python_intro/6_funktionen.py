# Eine Funktion mit einer Bedingung
def even_or_odd(number):
    if number % 2 == 0:
        return "Gerade Zahl"
    else:
        return "Ungerade Zahl"

a = even_or_odd(10)  # Test mit einer geraden Zahl
b = even_or_odd(11)  # Test mit einer ungeraden Zahl

print(a)
print(b)


# Eine Funktion mit einer Schleife und Bedingung
def find_even_numbers(numbers):
    even_numbers = []
    for number in numbers:
        if number % 2 == 0:
            even_numbers.append(number)
    return even_numbers

print(find_even_numbers([1, 2, 3, 4, 5, 6]))
