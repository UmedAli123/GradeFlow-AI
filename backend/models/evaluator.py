from sentence_transformers import SentenceTransformer, util
from .preprocessor import preprocess_text
import torch

class RuleBasedEvaluator:
    def __init__(self):
        pass
        
    def evaluate(self, model_answer, student_answer, total_marks):
        """
        Extract key terms and phrases from model answers.
        Match these keywords with student answers to determine coverage.
        Calculate score based on percentage of matched keywords.
        """
        # Preprocess both answers to get keywords
        model_keywords = set(preprocess_text(model_answer).split())
        student_keywords = set(preprocess_text(student_answer).split())
        
        if not model_keywords:
            return 0.0, 0.0
            
        # Calculate coverage (intersection over model keywords)
        matched = model_keywords.intersection(student_keywords)
        coverage = len(matched) / len(model_keywords)
        
        # Assign marks proportionally
        predicted_marks = round(coverage * total_marks, 2)
        
        return predicted_marks, coverage

class NeuralEvaluator:
    def __init__(self):
        # Load the pre-trained sentence transformer model
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        
    def evaluate(self, model_answer, student_answer, total_marks):
        """
        Use sentence-transformers to generate embeddings for both answers.
        Calculate cosine similarity to measure semantic similarity.
        Map similarity score to marks based on thresholds.
        """
        if not isinstance(model_answer, str) or not isinstance(student_answer, str):
            return 0.0, 0.0
        if not model_answer.strip() or not student_answer.strip():
            return 0.0, 0.0
            
        # Compute embeddings
        emb1 = self.model.encode(model_answer, convert_to_tensor=True)
        emb2 = self.model.encode(student_answer, convert_to_tensor=True)
        
        # Compute cosine similarity
        cosine_sim = util.cos_sim(emb1, emb2).item()
        
        # Ensure it's between 0 and 1
        similarity = max(0.0, min(1.0, cosine_sim))
        
        # Map similarity to marks based on thresholds
        if similarity < 0.3:
            predicted_marks = 0.0
        elif similarity > 0.85:
            predicted_marks = total_marks
        else:
            # Linear scaling between 0.3 and 0.85
            scaled = (similarity - 0.3) / (0.85 - 0.3)
            predicted_marks = round(scaled * total_marks, 2)
            
        return predicted_marks, similarity
