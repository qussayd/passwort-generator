import random
import string

def generate_password(length=16, use_upper=True, use_digits=True, use_symbols=True):
    chars = string.ascii_lowercase
    if use_upper:
        chars += string.ascii_uppercase
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += "!@#$%^&*()-_=+"

    password = ''.join(random.choice(chars) for _ in range(length))
    return password

if __name__ == "__main__":
    try:
        length = int(input("Wie lange soll das Passwort sein? "))
    except ValueError:
        length = 16
        print("Ungültige Eingabe, benutze Standardlänge 16.")

    pw = generate_password(length)
    print(f"Generiertes Passwort: {pw}")
