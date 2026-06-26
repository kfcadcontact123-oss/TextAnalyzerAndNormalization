def word_frequency(tokens):
    counter = {}
    for word in tokens:
        if word not in counter:
            counter[word] = 0
        counter[word]+=1
    sorted_words = sorted(
        counter.items(),
        key = lambda x:x[1],
        reverse = True
    )
    output = []
    for i in range(len(counter)):
        the_word, count = sorted_words[i]
        output.append(f"{the_word} : {count}")
    return output
def remove_stopwords(
        tokens,
        stopwords
):
    filter = []
    for word in tokens:
        if word not in stopwords:
            filter.append(word)
    return filter
def vocabulary_size(token):
    return len(set(token))