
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

hausa_dictionary = {
    "come": "zo",
    "go": "je",
    "eat": "ci",
    "drink": "sha",
    "sleep": "barci",
    "water": "ruwa",
    "food": "abinci",
    "house": "gida",
    "man": "namiji",
    "woman": "mace",
    "child": "yaro",
    "father": "uba",
    "mother": "uwa",
    "friend": "aboki",
    "money": "kudi",
    "book": "littafi",
    "sun": "rana",
    "moon": "wata",
    "love": "so",
    "god": "allah"
}

yoruba_dictionary = {
    "come": "wa",
    "go": "lo",
    "eat": "je",
    "drink": "mu",
    "sleep": "sun",
    "water": "omi",
    "food": "ounje",
    "house": "ile",
    "man": "okunrin",
    "woman": "obinrin",
    "child": "omo",
    "father": "baba",
    "mother": "iya",
    "friend": "ore",
    "money": "owo",
    "book": "iwe",
    "sun": "oorun",
    "moon": "osupa",
    "love": "ife",
    "god": "olorun"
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

      elif language == "hausa":
        if word not in hausa_dictionary:
            print("Sorry we dont have this word")
        else:
            print(hausa_dictionary[word])

     elif language == "yoruba":
        if word not in yoruba_dictionary:
            print("Sorry we dont have this word")
        else:
            print(yoruba_dictionary[word])


    else:
        print("Sorry we dont have this language")

    again = input("Would you like to check another word? (yes/no): ").lower()
