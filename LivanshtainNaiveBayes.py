import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import Levenshtein
import pickle


with open('naive_bayes_model.pkl', 'rb') as model_file, open('vectorizer.pkl', 'rb') as vectorizer_file:
    model = pickle.load(model_file)
    vectorizer = pickle.load(vectorizer_file)


word_frequencies = pd.read_csv('word_frequencies1.csv')
word_list = word_frequencies['word'].tolist()
word_set = set(word_list)
frequency_list = word_frequencies['frequency'].tolist()
word_freq_dict = dict(zip(word_list, frequency_list))


def levenshtein_correct(word):

    if word in word_set:
        return word

    closest_word = min(word_freq_dict.keys(), key=lambda x: Levenshtein.distance(word, x))
    distance = Levenshtein.distance(word, closest_word)


    if distance > 2:
        return None
    return closest_word


def combined_correction(text):

    words = text.split()
    corrected_words = []

    for word in words:

        if word in word_set:
            corrected_words.append(word)
            continue


        corrected_word = levenshtein_correct(word)

        if corrected_word:
            corrected_words.append(corrected_word)
        else:

            transformed_word = vectorizer.transform([word])
            naive_bayes_prediction = model.predict(transformed_word)[0]
            corrected_words.append(naive_bayes_prediction)

    return " ".join(corrected_words)



if __name__ == "__main__":
    while True:
        user_input = input()
        corrected_text = combined_correction(user_input)
        print(f"Corrected text: {corrected_text}")
