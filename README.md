============================================================
STUDENT MENTAL HEALTH PREDICTION SYSTEM (ML PROJECT)
============================================================

1. PROJECT OVERVIEW:
-------------------
This project is a Full-Stack Machine Learning web application designed 
to predict the risk of Depression and Anxiety in students based on their 
academic and demographic data.

2. DATASET USED:
----------------
* Source: Kaggle (Student Mental Health dataset).
* Features analyzed by the model:
  - Gender (Male / Female)
  - Age
  - Current Academic Year (Year 1, 2, 3, 4)
  - Current CGPA
  - Marital Status (Married / Unmarried)

3. HOW IT WORKS (THE ARCHITECTURE):
----------------------------------
* FRONTEND (index.html): 
  A user-friendly web interface where a user enters student details. 
  It sends this data to the backend server using an API request.

* BACKEND SERVER (app.py): 
  Built using Flask (Python). It acts as a bridge between the user interface 
  and the AI models. It receives data from the frontend and passes it to the models.

* MACHINE LEARNING MODELS (.pkl files):
  Two separate Machine Learning models (depression_model.pkl and anxiety_model.pkl) 
  were trained in a Jupyter Notebook (Untitled.ipynb). These models analyze the 
  input patterns and output whether the student has a HIGH or LOW risk.

4. CURRENT STATUS:
-----------------
* Backend is successfully running on http://127.0.0.1:5000
* Frontend is fully integrated and communicating with the backend.


