from flask import Flask, request, jsonify
from flask_cors import CORS
from models.evaluator import RuleBasedEvaluator, NeuralEvaluator
import database
import pandas as pd
import io

app = Flask(__name__)
CORS(app)

# Initialize DB
database.init_db()

# Initialize Models
print("Loading NLP Models...")
rule_based_model = RuleBasedEvaluator()
neural_model = NeuralEvaluator()
print("Models loaded successfully.")

@app.route('/api/evaluate', methods=['POST'])
def evaluate():
    data = request.json
    question = data.get('question', '')
    model_answer = data.get('model_answer', '')
    student_answer = data.get('student_answer', '')
    model_type = data.get('model_type', 'Neural') # 'Neural' or 'Rule-Based'
    total_marks = float(data.get('total_marks', 5.0))
    teacher_marks = data.get('teacher_marks', None)
    
    if not model_answer or not student_answer:
        return jsonify({"error": "Model answer and student answer are required."}), 400
        
    if model_type == 'Rule-Based':
        predicted_marks, similarity = rule_based_model.evaluate(model_answer, student_answer, total_marks)
    else:
        predicted_marks, similarity = neural_model.evaluate(model_answer, student_answer, total_marks)
        
    # Save to history
    database.save_evaluation(
        question, model_answer, student_answer, model_type, 
        predicted_marks, similarity, teacher_marks, total_marks
    )
    
    return jsonify({
        "predicted_marks": predicted_marks,
        "similarity_score": round(similarity * 100, 2),
        "feedback": "Excellent!" if predicted_marks >= total_marks * 0.8 else "Good attempt, but missing key concepts."
    })

@app.route('/api/history', methods=['GET', 'DELETE'])
def history_handler():
    if request.method == 'DELETE':
        database.clear_history()
        return jsonify({"message": "History cleared successfully."})
    history = database.get_history()
    return jsonify(history)

@app.route('/api/upload', methods=['POST'])
def upload_dataset():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    try:
        # Read CSV
        df = pd.read_csv(file)
        required_cols = ['questions', 'model_answer', 'student_answer', 'teacher_marks', 'total_marks']
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            return jsonify({"error": f"Missing required columns: {missing_cols}"}), 400
            
        # Return first 100 rows for dataset viewing
        preview = df.head(100).to_dict(orient='records')
        return jsonify({
            "message": f"Successfully loaded {len(df)} records.",
            "preview": preview,
            "total_records": len(df)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
