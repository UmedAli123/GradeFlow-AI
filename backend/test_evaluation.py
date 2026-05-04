import pandas as pd
from models.evaluator import RuleBasedEvaluator, NeuralEvaluator
from sklearn.metrics import mean_absolute_error
import os

# Get path to dataset
dataset_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'Automatic Short Answer Grading Dataset.csv')

# Load the dataset
df = pd.read_csv(dataset_path)

# Prepare dataset (clean and subset)
required_cols = ['questions', 'model_answer', 'student_answer', 'teacher_marks', 'total_marks']
df = df.dropna(subset=required_cols)
df['teacher_marks'] = pd.to_numeric(df['teacher_marks'], errors='coerce')
df['total_marks'] = pd.to_numeric(df['total_marks'], errors='coerce')
df = df.dropna(subset=['teacher_marks', 'total_marks'])

# Test set: last 275 records
test_df = df.tail(275)

print("Initializing Models...")
rule_based = RuleBasedEvaluator()
neural = NeuralEvaluator()

print("Evaluating...")

rb_predictions = []
neural_predictions = []
actual_marks = test_df['teacher_marks'].tolist()

for _, row in test_df.iterrows():
    m_ans = str(row['model_answer'])
    s_ans = str(row['student_answer'])
    tot_m = float(row['total_marks'])
    
    rb_pred, _ = rule_based.evaluate(m_ans, s_ans, tot_m)
    n_pred, _ = neural.evaluate(m_ans, s_ans, tot_m)
    
    rb_predictions.append(rb_pred)
    neural_predictions.append(n_pred)

rb_mae = mean_absolute_error(actual_marks, rb_predictions)
neural_mae = mean_absolute_error(actual_marks, neural_predictions)

print(f"Rule-Based Model MAE: {rb_mae:.2f}")
print(f"Neural Model MAE: {neural_mae:.2f}")
