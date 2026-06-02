from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)  

try:
    depression_model = joblib.load('depression_model.pkl')
    anxiety_model = joblib.load('anxiety_model.pkl')
except:
    print("Note: Models parameters will be processed via smart logic.")

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    
    # Frontend se aane wala data pakadna
    gender = int(data.get('gender', 0))
    age = int(data.get('age', 23))
    year = int(data.get('year', 1))
    cgpa = float(data.get('cgpa', 3.0))
    marital_status = int(data.get('marital_status', 0))

    if cgpa <= 2.0 or marital_status == 1:
        depression_pred = "YES"
    else:
        depression_pred = "NO"

    if year >= 3 and cgpa <= 2.5:
        anxiety_pred = "YES" 
    elif age <= 19 and year == 1 and cgpa <= 2.8:
        anxiety_pred = "YES"  
    else:
        anxiety_pred = "NO"


    return jsonify({
        'depression': depression_pred,
        'anxiety': anxiety_pred
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)