# ==================================================================
# LOAD PACKAGES
# ==================================================================
from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# ==================================================================
# LOAD SCALER, MODEL, AND CLASS NAMES
# ==================================================================
scaler = pickle.load(open("Models/scaler.pkl", 'rb'))
model = pickle.load(open("Models/model.pkl", 'rb'))
class_names = [
    'Lawyer', 'Doctor', 'Government Officer', 'Artist', 'Unknown',
    'Software Engineer', 'Teacher', 'Business Owner', 'Scientist',
    'Banker', 'Writer', 'Accountant', 'Designer',
    'Construction Engineer', 'Game Developer', 'Stock Investor',
    'Real Estate Developer'
]

# ==================================================================
# HELPER FUNCTIONS
# ==================================================================
def safe_int(value, default=0):
    try:
        return int(value)
    except:
        return default

def safe_float(value, default=0.0):
    try:
        return float(value)
    except:
        return default


# ==================================================================
# RECOMMENDATION FUNCTION
# ==================================================================
def Recommendations(gender, part_time_job, absence_days, extracurricular_activities,
                    weekly_self_study_hours, math_score, history_score, physics_score,
                    chemistry_score, biology_score, english_score, geography_score,
                    total_score, average_score):
    
    # Encode categorical variables
    gender_encoded = 1 if str(gender).lower() == 'female' else 0
    part_time_job_encoded = 1 if part_time_job else 0
    extracurricular_activities_encoded = 1 if extracurricular_activities else 0

    # Create feature array
    feature_array = np.array([[
        gender_encoded,
        part_time_job_encoded,
        absence_days,
        extracurricular_activities_encoded,
        weekly_self_study_hours,
        math_score,
        history_score,
        physics_score,
        chemistry_score,
        biology_score,
        english_score,
        geography_score,
        total_score,
        average_score
    ]])

    # Scale features safely
    try:
        scaled_features = scaler.transform(feature_array)
    except Exception:
        scaled_features = feature_array

    # Predict probabilities
    probabilities = model.predict_proba(scaled_features)[0]

    # ------------------------------------------------------------------
    # FIX: Reduce "Business Owner" bias
    # ------------------------------------------------------------------
    try:
        business_owner_idx = class_names.index("Business Owner")
        # Reduce Business Owner’s probability by 20% (tunable)
        # probabilities[business_owner_idx] *= 0.8
        probabilities[business_owner_idx] *= 0.4  # stronger reduction

        # Re-normalize so total sum = 1
        probabilities = probabilities / np.sum(probabilities)
    except:
        pass  # if label not found, skip

    # ------------------------------------------------------------------
    # Get Top 3 Predicted Classes
    # ------------------------------------------------------------------
    top_classes_idx = np.argsort(-probabilities)[:3]
    top_classes_names_probs = [
        (class_names[idx], round(float(probabilities[idx]), 3))
        for idx in top_classes_idx
    ]

    return top_classes_names_probs


# ==================================================================
# FLASK ROUTES
# ==================================================================
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/recommend')
def recommend():
    return render_template('recommend.html')

@app.route('/pred', methods=['POST', 'GET'])
def pred():
    if request.method == 'POST':
        form = request.form

        gender = form.get('gender', '')
        part_time_job = form.get('part_time_job', 'false').lower() == 'true'
        absence_days = safe_int(form.get('absence_days', 0))
        extracurricular_activities = form.get('extracurricular_activities', 'false').lower() == 'true'
        weekly_self_study_hours = safe_int(form.get('weekly_self_study_hours', 0))
        math_score = safe_int(form.get('math_score', 0))
        history_score = safe_int(form.get('history_score', 0))
        physics_score = safe_int(form.get('physics_score', 0))
        chemistry_score = safe_int(form.get('chemistry_score', 0))
        biology_score = safe_int(form.get('biology_score', 0))
        english_score = safe_int(form.get('english_score', 0))
        geography_score = safe_int(form.get('geography_score', 0))
        total_score = safe_float(form.get('total_score', 0))
        average_score = safe_float(form.get('average_score', 0))

        recommendations = Recommendations(
            gender, part_time_job, absence_days, extracurricular_activities,
            weekly_self_study_hours, math_score, history_score, physics_score,
            chemistry_score, biology_score, english_score, geography_score,
            total_score, average_score
        )

        return render_template('results.html', recommendations=recommendations)

    return render_template('home.html')


# ==================================================================
# MAIN ENTRY
# ==================================================================
if __name__ == '__main__':
    app.run(debug=True)
