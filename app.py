def get_user_inputs():
    adjective1 = input("Enter an adjective: ")
    noun1 = input("Enter a noun: ")
    place1 = input("Enter a place: ")
    adjective2 = input("Enter another adjective: ")
    noun2 = input("Enter another noun: ")
    number = input("Enter a number: ")
    clothing_item_plural = input("Enter a clothing item (plural): ")
    adjective3 = input("Enter a third adjective: ")
    animal = input("Enter an animal: ")
    language = input("Enter a language: ")
    exclamation = input("Enter an exclamation: ")
    noun3 = input("Enter a third noun: ")
    verb_past_tense = input("Enter a verb in the past tense: ")
    place2 = input("Enter another place: ")
    adjective4 = input("Enter a fourth adjective: ")
    noun_plural = input("Enter a noun (plural): ")
    amount = input("Enter an amount: ")
    food = input("Enter a type of food: ")
    verb_ing = input("Enter a verb ending in -ing: ")
    return adjective1, noun1, place1, adjective2, noun2, number, clothing_item_plural, adjective3, animal, language, exclamation, noun3, verb_past_tense, place2, adjective4, noun_plural, amount, food, verb_ing

def generate_mad_lib(inputs):
    adjective1, noun1, place1, adjective2, noun2, number, clothing_item_plural, adjective3, animal, language, exclamation, noun3, verb_past_tense, place2, adjective4, noun_plural, amount, food, verb_ing = inputs
    mad_lib = f"One day, a {adjective1} {noun1} decided to go on a trip to {place1}. They packed a {adjective2} {noun2} and a {number} pairs of {clothing_item_plural}. On the way, they met a {adjective3} {animal} who could speak fluent {language}. The animal said '{exclamation}! You look like you need a {noun3}!' Together they {verb_past_tense} all the way to {place2} where they discovered a {adjective4} castle made entirely of {noun_plural}. They celebrated by eating {amount} bowls of {food} and {verb_ing} until sunrise."
    return mad_lib

def main():
    inputs = get_user_inputs()
    story = generate_mad_lib(inputs)
    print(story)

main()