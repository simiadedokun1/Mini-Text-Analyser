import clean_text, count_words
def analyse_text(text):
    words = clean_text(text)
    frequency = count_words(words)
    # edge case
    if not frequency:
        print("No words entered.")
        return

    total_words = sum(frequency.values())
    unique_words = len(frequency)
    most_common = max(frequency, key=frequency.get)
    # max(frequency, key=frequency.get) looks at all keys
    # compares their frequency values and returns the largest value

    print("Total words:", total_words)
    print("Unique words:", unique_words)
    print("Most frequent word:", most_common)