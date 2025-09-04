# Program to reverse each word in a sentence

def reverse_word(sentence):
    words = sentence.split()
    reversed_word = [word[::-1] for word in words]
    return " ".join(reversed_word)

print(reverse_word("I am an angel or a demon?"))
