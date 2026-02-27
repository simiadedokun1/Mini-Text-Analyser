import string
def clean_text(text):
    text = text.lower() # converts the text to lowercase
    for char in string.punctuation: # string.punctuation is a predifined string containing all common punctuation characters
        text = text.replace(char,"") # remove all punctuation from the text
    return text.split() # splits text by whitespace and returns a list of words