import csv
import os
import pandas as pd
import random
import re


def path_of_csv_files(path_to_directory="C:/Users/Hayk/PycharmProjects/pythonProject2/Tert_am_dataset/"):
    return [os.path.join(path_to_directory, file_name) for file_name in os.listdir(path_to_directory) if file_name.endswith('.csv')]


def read_csv(csv_path):
    set_of_sentences = []
    with open(csv_path, "r", encoding="utf-8") as csv_file:
        csv_reader = csv.reader(csv_file)
        next(csv_reader)
        for text in csv_reader:
            if len(text) > 2:
                tmp = text[2].replace("\n", "").replace("։", ":").split(":")
                set_of_sentences.extend(i.strip(' ,;') for i in tmp)
    return set_of_sentences


def clean_text(text):
    text = text.lower()
    text = re.sub(r"\b\d+([\.,]\d+)?%?\b", "", text)
    text = re.sub(r"\b\d+-[^\s]+\b", "", text)
    text = re.sub(r"[^\u0561-\u0587\u0531-\u0556\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def introduce_errors(text: str, error_rate=0.1):
    all_armenian_letters = ["ա", "բ", "գ", "դ", "ե", "զ", "է", "ը", "թ", "ժ", "ի", "լ", "խ", "ծ", "կ", "հ", "ձ", "ղ",
                            "ճ", "մ", "յ", "ն", "շ", "ո", "չ", "պ", "ջ", "ռ", "ս", "վ", "տ", "ր", "ց", "ու", "փ", "ք", "և",
                            "օ", "ֆ"]

    words = text.split()
    text_with_errors = []
    error_inserted = False

    for word in words:
        if len(word) == 1:
            text_with_errors.append(word)
            continue

        list_of_words_letters = list(word)


        if not error_inserted or random.random() < error_rate:
            error_type = random.choice(["swap", "add", "remove", "replace"])
            error_inserted = True

            if error_type == "replace":
                symbol_rand_index = random.randint(0, len(word) - 1)
                list_of_words_letters[symbol_rand_index] = random.choice(all_armenian_letters)

            elif error_type == "add":
                symbol_rand_index = random.randint(0, len(word))
                list_of_words_letters.insert(symbol_rand_index, random.choice(all_armenian_letters))

            elif error_type == "remove" and len(word) > 1:
                symbol_rand_index = random.randint(0, len(word) - 1)
                list_of_words_letters.pop(symbol_rand_index)

            elif error_type == "swap" and len(word) > 2:
                symbol_rand_index = random.randint(0, len(word) - 2)
                list_of_words_letters[symbol_rand_index], list_of_words_letters[symbol_rand_index + 1] = \
                    list_of_words_letters[symbol_rand_index + 1], list_of_words_letters[symbol_rand_index]

        text_with_errors.append("".join(list_of_words_letters))

    return " ".join(text_with_errors), text


if __name__ == "__main__":
    list_of_paths = path_of_csv_files()
    all_sentences = []

    for path in list_of_paths:
        all_sentences.extend(read_csv(path))

    data = {"original_text": [], "corrected_text": []}


    max_pairs = 10000
    current_pairs = 0

    for sentence in all_sentences:
        if current_pairs >= max_pairs:
            break

        cleaned_sentence = clean_text(sentence)
        if cleaned_sentence:
            original_text, corrected_text = introduce_errors(cleaned_sentence)
            if original_text and corrected_text and len(corrected_text.split()) <= 5:
                data["original_text"].append(original_text)
                data["corrected_text"].append(corrected_text)
                current_pairs += 1

    df = pd.DataFrame(data)
    df.to_csv('armenian_cleaned_dataset.csv', index=False, encoding='utf-8')
    print("✅ armenian_cleaned_dataset.csv успешно создан!")
    print(f"Количество пар в датасете: {len(df)}")
