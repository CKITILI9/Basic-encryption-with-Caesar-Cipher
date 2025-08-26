#!/usr/bin/env python3
# A simple script that encrypts and decrypts letters by shifting them with other letters.

def encrypt(text):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = ""
    for letter in text:
        if letter in alphabet:
            position = alphabet.index(letter)
            new_position = (position + 3) % 26
            result += alphabet[new_position]
        else:
            result += letter
    return result

def decrypt(text):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    result = ""
    for letter in text:
        if letter in alphabet:
            position = alphabet.index(letter)
            new_position = (position - 3) % 26
            result += alphabet[new_position]
        else:
            result += letter
    return result

message = input("Enter a message: ")
encrypted = encrypt(message)
print("Encrypted:", encrypted)

decrypted = decrypt(encrypted)
print("Decrypted:", decrypted)

