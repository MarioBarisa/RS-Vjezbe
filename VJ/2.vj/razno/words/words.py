"""
Glavni zadatak: 71A Way Too Long Words

Dobiješ n riječi. Ako riječ ima više od 10 znakova, treba je skratiti u oblik: prvo slovo + broj slova između + zadnje slovo. Ostale riječi ispiši nepromijjenjene.

Ulaz:
4
word
localization
internationalization
pneumonoultramicroscopicsilicovolcanoconiosis

Izlaz:
word
l10n
i18n
p43s
"""

def shorten(word):
    if len(word)>10:
        return word[0]+str(len(word)-2)+word[len(word)-1]
    return word

if __name__ == '__main__':
    print(shorten('4'))
    print(shorten('word'))
    print(shorten('localization'))
    print(shorten('pneumonoultramicroscopicsilicovolcanoconiosis'))
    print(shorten('hello'))  # hello
    print(shorten('abcdefghij'))  # abcdefghij (točno 10)
    print(shorten('abcdefghijk'))  # a9k (11 znakova)