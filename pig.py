def pig_latin(sentence):

    # Helper function to process one word
    def pig_latin_single_word(word):

        vowels = ['a', 'e', 'i', 'o', 'u']

        if word[0].lower() in vowels:
            return word

        pig_latin_word = word[1:] + word[0] + 'ay'

        return pig_latin_word

    new_sentence = sentence.split()
    result = []

    for word in new_sentence:

        new_word = pig_latin_single_word(word)       
        result.append(new_word)

    return " ".join(result)

# Time Complexity: O(n)
# Space Complexity: O(n)
            

# Test cases
assert pig_latin("something") == "omethingsay"
assert pig_latin("awesome") == "awesome"
assert pig_latin("latin is a hard language") == "atinlay is a ardhay anguagelay"
assert pig_latin("y") == "yay"
assert pig_latin("e") == "e"

print("All tests passed!")
print("Discuss time and space complexity if there's time remaining")