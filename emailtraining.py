import pandas as pd
from collections import Counter


# slice up our dataset into training and testing
emails = pd.read_csv("combined_data.csv")

spam_frame = emails[emails["label"] == 1]
ham_frame = emails[emails["label"] == 0]


spam_train = spam_frame["text"].iloc[: len(spam_frame) // 2].tolist()
spam_test = spam_frame["text"].iloc[len(spam_frame) // 2 :].tolist()
ham_train = ham_frame["text"].iloc[: len(ham_frame) // 2].tolist()
ham_test = ham_frame["text"].iloc[len(ham_frame) // 2 :].tolist()

# begin calculating the probabilities we need
prob_spam = len(spam_train) / (len(spam_train) + len(ham_train))
prob_ham = len(ham_train) / (len(spam_train) + len(ham_train))

spam_words = []
for text in spam_train:
    list_of_text = text.split()
    for word in list_of_text:
        spam_words.append(word.lower())

spam_word_counts = dict(Counter(spam_words))

for word in spam_word_counts:
    spam_word_counts[word] = spam_word_counts[word] / len(spam_train)

ham_words = []
for text in ham_train:
    list_of_text = text.split()
    for word in list_of_text:
        ham_words.append(word.lower())

ham_word_counts = dict(Counter(ham_words))

for word in ham_word_counts:
    ham_word_counts[word] = ham_word_counts[word] / len(ham_train)

tests = []
for i in ham_test:
    tests.append(i)

for i in spam_test:
    tests.append(i)

for sentence in tests:
    spam_amt 
    sentence_as_list = sentence.split()
    for word in sentence_as_list:
        
