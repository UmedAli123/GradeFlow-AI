# 🎓 GradeFlow AI: Intelligent Short Answer Grading System

GradeFlow AI is a sophisticated, AI-driven platform designed to automate and enhance the grading of short-answer questions. By leveraging both rule-based heuristics and advanced neural network embeddings, GradeFlow AI provides accurate, consistent, and instant feedback for students and educators alike.

![GradeFlow AI Banner](https://img.shields.io/badge/AI-Grading_System-blue?style=for-the-badge&logo=probot)
![Tech Stack](https://img.shields.io/badge/Python-Flask-lightgrey?style=for-the-badge&logo=python)
![Frontend](https://img.shields.io/badge/Frontend-Glassmorphic_UI-purple?style=for-the-badge&logo=html5)

## 🌟 Key Features

- **Dual-Model Evaluation**: Choose between a high-precision **Neural Network** model (Semantic Similarity) and a fast **Rule-Based** evaluator.
- **Real-time Scoring**: Get instant predicted marks and similarity percentages based on model answers.
- **Interactive Dashboard**: A premium, glassmorphic user interface for a seamless grading experience.
- **Evaluation History**: Automatically tracks all grading sessions with the ability to review or clear history.
- **Dataset Analysis**: Support for CSV uploads to visualize and analyze grading datasets.
- **Semantic Feedback**: Generates intelligent feedback based on the proximity of the student's answer to the reference model.

## 🛠️ Technology Stack

- **Backend**: Python, Flask, Flask-CORS
- **AI/ML**: NLP (Sentence Transformers / Rule-based heuristics)
- **Database**: SQLite3
- **Frontend**: Vanilla HTML5, Modern CSS (Glassmorphism), JavaScript (ES6+)

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/UmedAli123/GradeFlow-AI.git
   cd GradeFlow-AI
   ```

2. **Run the Setup Script**:
   ```bash
   bash setup.sh
   ```
   *This will create a virtual environment and install all necessary dependencies.*

### Running the Application

GradeFlow AI requires two services to be running simultaneously:

#### 1. Start the Backend (API)
```bash
source venv/bin/activate
cd backend
python3 app.py
```
*The backend will run on `http://localhost:5000`.*

#### 2. Start the Frontend (UI)
Open a new terminal window:
```bash
cd frontend
python3 -m http.server 8000
```
*The UI will be accessible at `http://localhost:8000`.*

## 📂 Project Structure

```
GradeFlow_AI/
├── backend/            # Flask API, AI Models, & Database logic
│   ├── models/         # NLP Evaluation Engines
│   ├── database.py     # SQLite Integration
│   └── app.py          # Main API Server
├── frontend/           # Web Interface
│   ├── static/         # CSS and JS assets
│   └── index.html      # Main Dashboard
├── requirements.txt    # Python Dependencies
└── setup.sh            # Automated Environment Setup
```

## 📜 License
Distributed under the MIT License. See `LICENSE` for more information.

---
Developed with ❤️ by [Umed Ali](https://github.com/UmedAli123)
