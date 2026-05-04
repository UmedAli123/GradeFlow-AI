import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'history.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS evaluation_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            model_answer TEXT,
            student_answer TEXT,
            model_type TEXT,
            predicted_marks REAL,
            similarity_score REAL,
            teacher_marks REAL,
            total_marks REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_evaluation(question, model_answer, student_answer, model_type, predicted_marks, similarity_score, teacher_marks, total_marks):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        INSERT INTO evaluation_history (question, model_answer, student_answer, model_type, predicted_marks, similarity_score, teacher_marks, total_marks)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (question, model_answer, student_answer, model_type, predicted_marks, similarity_score, teacher_marks, total_marks))
    conn.commit()
    conn.close()

def get_history():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('SELECT * FROM evaluation_history ORDER BY timestamp DESC')
    rows = c.fetchall()
    conn.close()
    return [dict(ix) for ix in rows]

def clear_history():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('DELETE FROM evaluation_history')
    conn.commit()
    conn.close()
