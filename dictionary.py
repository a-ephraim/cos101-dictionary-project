
igala_dictionary = {
    "come": "wa",
    "go": "le",
    "eat": "je",
    "drink": "mwa",
    "sleep": "lelu",
    "water": "omi",
    "food": "uje",
    "house": "unyi",
    "man": "onekele",
    "woman": "onobule",
    "child": "oma",
    "father": "ata",
    "mother": "iye",
    "friend": "onukwu",
    "money": "oko",
    "book": "otakada",
    "sun": "oruka",
    "moon": "ochu",
    "love": "ufedo",
    "god": "ojo"
}

again = "yes"

while again == "yes":
    language = input("Enter a language: ").lower()
    word = input("Enter a word: ").lower()

    if language == "igala":
        if word not in igala_dictionary:
            print("Sorry we dont have this word")
        else:
            print(igala_dictionary[word])

    

    else:
        print("Sorry we dont have this language")

    again = input("Would you like to check another word? (yes/no): ").lower()
