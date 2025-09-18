import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle


dataset_path = 'armenian_cleaned_dataset.csv'
model_path = 'naive_bayes_model.pkl'
vectorizer_path = 'vectorizer.pkl'
max_samples = 10000


print("Loading data...")
data = pd.read_csv(dataset_path, encoding='utf-8')


data = data.sample(min(max_samples, len(data)))
data.dropna(inplace=True)


print("Data vectorization...")
vectorizer = CountVectorizer(analyzer='char', ngram_range=(2, 3), lowercase=True, max_features=50000, min_df=2)
X = vectorizer.fit_transform(data['original_text'])
y = data['corrected_text']


print("Training of Multinomial Naive Bayes...")
model = MultinomialNB()
model.fit(X, y)


print("Save trained model and vectorization...")
with open(model_path, 'wb') as model_file:
    pickle.dump(model, model_file)

with open(vectorizer_path, 'wb') as vec_file:
    pickle.dump(vectorizer, vec_file)

print("The model is successfully trained and vectorized")
