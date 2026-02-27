def count_words(words): # function to count the number of words in a list of words 
    frequency = {} # initialises empty dictionary
    for word in words: # iterates through list
        frequency[word] = frequency.get(word,0)+1 # increments an add (by 1) to the frequency count
    return frequency # returns completed dictionary