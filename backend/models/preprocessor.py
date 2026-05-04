import pandas as pd
import spacy
import re
import string

# Load English tokenizer, tagger, parser, NER and word vectors
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    import subprocess
    import sys
    subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
    nlp = spacy.load("en_core_web_sm")

def clean_dataset(df):
    """
    Clean and standardize dataset before model processing.
    - Remove missing or incomplete records
    - Ensure consistent column naming
    - Normalize marks
    """
    df_clean = df.copy()
    
    required_cols = ['questions', 'model_answer', 'student_answer', 'teacher_marks', 'total_marks']
    
    # Remove rows with NaN in required columns
    df_clean = df_clean.dropna(subset=required_cols)
    
    # Convert marks to numeric, coercing errors to NaN and drop them
    df_clean['teacher_marks'] = pd.to_numeric(df_clean['teacher_marks'], errors='coerce')
    df_clean['total_marks'] = pd.to_numeric(df_clean['total_marks'], errors='coerce')
    df_clean = df_clean.dropna(subset=['teacher_marks', 'total_marks'])
    
    # Normalize marks (0 to 1 scale)
    df_clean['normalized_marks'] = df_clean['teacher_marks'] / df_clean['total_marks']
    
    # Clip normalized marks to be strictly between 0 and 1
    df_clean['normalized_marks'] = df_clean['normalized_marks'].clip(0, 1)
    
    return df_clean

def preprocess_text(text):
    """
    Prepare textual data for machine learning models.
    - Remove punctuation, special characters
    - Lowercase
    - Tokenization
    - Remove stopwords
    - Lemmatization
    """
    if not isinstance(text, str):
        return ""
        
    text = text.lower()
    
    # Remove punctuation and special characters using regex
    text = re.sub(f"[{re.escape(string.punctuation)}]", " ", text)
    
    # Process with spacy
    doc = nlp(text)
    
    # Tokenization, remove stopwords, and lemmatization
    tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_space]
    
    return " ".join(tokens)
