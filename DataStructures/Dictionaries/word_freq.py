# Word frequency counter
def count_freq(sentence):
    freq = {}
    for word in sentence.lower().split():
        freq[word] = freq.get(word, 0) + 1
        print("word: ", freq[word])
    return freq

print(count_freq("the cat sat on the mat the cat"))