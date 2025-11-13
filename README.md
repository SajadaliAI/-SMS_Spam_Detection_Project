# 📱 SMS Spam Detection using NLP & Machine Learning

This project builds a **SMS Spam Detection model** that classifies SMS messages as **Spam** or **Ham** (not spam) using NLP techniques and machine learning.

---

## 🎯 Objective
To automatically detect and filter spam messages, helping users avoid unwanted messages and improving communication efficiency.

---

## 📊 Dataset Overview
Dataset: `sms_spam.csv`  

**Columns include:**  
- `text` → SMS message  
- `label` → Target variable (`spam` / `ham`)  

---

## 🧩 Steps Performed

### 🧹 1. Data Preprocessing
- Handled missing values  
- Text cleaning: lowercasing, punctuation removal, stopwords removal  
- Tokenization, lemmatization  

### 📊 2. Exploratory Data Analysis (EDA)
- Distribution of spam vs ham messages  
- Common words in spam and ham messages  
- Word clouds and frequency analysis  

### 🤖 3. Feature Extraction
- Bag-of-Words / TF-IDF vectorization  
- Optional: Word embeddings (Word2Vec / GloVe)  

### 📈 4. Model Training 
- Naive Bayes (MultinomialNB)  


### 📈 5. Model Evaluation
- Accuracy, Precision, Recall, F1-Score  
- Confusion Matrix  
- ROC Curve (for binary classification)  

### 💾 6. Model Saving
import pickle

# Save trained model
pickle.dump(model1, open("spam_model.pkl", "wb"))

# Save vectorizer (CountVectorizer / TfidfVectorizer)
pickle.dump(tfidf, open("vectorizer.pkl", "wb"))

