konsonanter = "bcdfghjklmnpqrstvwxz"

def till_rovarsprak(text):
    nytt = "" 
    for tecken in text:
        if tecken.lower() in konsonanter:
            if tecken.lower() == "x":
                nytt += "koksos"
            elif tecken.lower() == "c":
                nytt += "kok"
            else:
                nytt += tecken + "o" + tecken.lower()
        else:
            nytt += tecken
    return nytt


def fran_rovarsprak(text):
    nytt = ""
    i = 0
    while i < len(text):
        nytt += text [i]
        if text[i].lower in konsonanter:
            i += 3
        else:
            i += 1
    return nytt




def main():
    while True:
        print("1. Svenska till rövarspråket")
        print("2. Rövarspråket till Svenska")
        print("3. Avsluta")
        val = input("Val: ")

        if val == "1":
            text = input("Text: ")
            print(till_rovarsprak(text))
        elif val == "2":
            text = input("Text: ")
            print(fran_rovarsprak(text))
        elif val == "3":
            break
        else: 
            print("Fel val")


main()