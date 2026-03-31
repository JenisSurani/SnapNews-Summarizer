import streamlit as st
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
import heapq

nltk.download('punkt')
nltk.download('stopwords')

st.title("📰 SnapNews Summarizer")

text = st.text_area("Paste your news article here")

def summarize(text):
    stop_words = set(stopwords.words("english"))
    words = word_tokenize(text)

    freq_table = {}
    for word in words:
        word = word.lower()
        if word not in stop_words:
            freq_table[word] = freq_table.get(word, 0) + 1

    sentences = sent_tokenize(text)
    sentence_scores = {}

    for sent in sentences:
        for word in word_tokenize(sent.lower()):
            if word in freq_table:
                sentence_scores[sent] = sentence_scores.get(sent, 0) + freq_table[word]

    summary_sentences = heapq.nlargest(3, sentence_scores, key=sentence_scores.get)
    return " ".join(summary_sentences)

if st.button("Generate Summary"):
    if text:
        summary = summarize(text)
        st.subheader("Summary:")
        st.write(summary)
    else:
        st.warning("Please enter some text")