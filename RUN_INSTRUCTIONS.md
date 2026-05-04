=========================================================
GRADEFLOW AI - HOW TO RUN THE PROJECT
=========================================================

To run the project, you need to open two separate terminal windows. 
One will run the Backend (AI logic and database), and the other will run the Frontend (Web UI).

---------------------------------------------------------
STEP 1: CLEAR PORTS (Optional, only if you get "Address already in use" error)
---------------------------------------------------------
If the ports 5000 and 8000 are already in use, run this command in your terminal to free them up:
kill -9 $(lsof -t -i:5000) $(lsof -t -i:8000)

---------------------------------------------------------
STEP 2: RUN THE BACKEND (FLASK API)
---------------------------------------------------------
1. Open a new Terminal window.
2. Navigate to your project folder:
   cd /Users/datascientist/Downloads/AI_Work/GradeFlow_AI

3. Activate the virtual environment (where all libraries are installed):
   source venv/bin/activate

4. Go into the backend folder:
   cd backend

5. Start the server:
   python3 app.py

(Leave this terminal running. Do not close it.)

---------------------------------------------------------
STEP 3: RUN THE FRONTEND (WEB INTERFACE)
---------------------------------------------------------
1. Open a SECOND new Terminal window (Press Cmd + N or Cmd + T).
2. Navigate to the frontend folder of your project:
   cd /Users/datascientist/Downloads/AI_Work/GradeFlow_AI/frontend

3. Start the local web server:
   python3 -m http.server 8000

(Leave this terminal running as well.)

---------------------------------------------------------
STEP 4: OPEN THE WEBSITE
---------------------------------------------------------
Open your web browser (Chrome, Safari, etc.) and go to:
http://localhost:8000

=========================================================
HOW TO STOP THE SERVERS:
Go to each terminal window and press 'Ctrl + C' to shut down the server.
=========================================================
