import csv
import re
from collections import Counter
import pandas as pd



all_csv_path = """C:/Users/Hayk/PycharmProjects/pythonProject2/Tert_am_dataset/business.csv"""
#,
#             "C:/Users/Hayk/PycharmProjects/pythonProject2/Tert_am_dataset/corona.csv",
#             "C:/Users/Hayk/PycharmProjects/pythonProject2/Tert_am_dataset/culture.csv",
#             "C:/Users/Hayk/PycharmProjects/pythonProject2/Tert_am_dataset/events.csv",




list_of_words = []
if True:
# for csv_path in all_csv_path:
    with open(all_csv_path,"r", encoding="utf-8") as csv_file:
        csv_reader = csv.reader(csv_file)
        next(csv_reader)
        for text in csv_reader:

            tmp = text[2].replace(".", " ").split(" ")


            for i in tmp:
                i = re.sub(r"[^ևա-ֆ]"," ", i.lower())
                i_rep = i.replace(" ", "")
                if len(i_rep) >= 1:

                    list_of_words.append(i_rep)

word_freq = Counter(list_of_words) #frequency of words
words = set(list_of_words)


with open("words_dictionary1.txt", "w", encoding="utf-8") as f:
    for word in sorted(words):
        f.write(word+"\n")

word_freq_df = pd.DataFrame(word_freq.items(), columns=["word", "frequency"])
word_freq_df.sort_values("frequency", ascending=False).to_csv("word_frequencies1.csv", index=False, encoding="utf-8")
print(len(words))