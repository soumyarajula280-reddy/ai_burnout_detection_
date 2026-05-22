from flask import Flask, render_template, request
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)

# LOAD DATASET
df = pd.read_csv("burnout_with_daily_hours.csv")

# FEATURES
X = df[[
    'sleep_hours',
    'physical_activity_days',
    'work_hours_per_day',
    'screen_time_hours'
]]

# TARGET
y = df['burnout_level']

# TRAIN MODEL
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier()
model.fit(X_train, y_train)

# HOME PAGE
@app.route('/')
def home():
    return render_template('index.html')

# PREDICTION
@app.route('/predict', methods=['POST'])

def predict():

    sleep = float(request.form['sleep'])

    activity = int(request.form['activity'])

    work = float(request.form['work'])

    screen = float(request.form['screen'])

    lang = request.form['lang']

    prediction = model.predict([[sleep, activity, work, screen]])

    # LEVEL

    if prediction[0] == 0:
        level = "low"

    elif prediction[0] == 1:
        level = "medium"

    else:
        level = "high"

    # LANGUAGE OUTPUT

    if lang == "te":

        burnout = {
            "low": "తక్కువ బర్నౌట్",
            "medium": "మధ్యస్థ బర్నౌట్",
            "high": "అధిక బర్నౌట్"
        }[level]

    elif lang == "ta":

        burnout = {
            "low": "குறைந்த பர்ன்அவுட்",
            "medium": "மிதமான பர்ன்அவுட்",
            "high": "அதிக பர்ன்அவுட்"
        }[level]

    elif lang == "hi":

        burnout = {
            "low": "कम बर्नआउट",
            "medium": "मध्यम बर्नआउट",
            "high": "उच्च बर्नआउट"
        }[level]

    else:

        burnout = {
            "low": "Low Burnout",
            "medium": "Medium Burnout",
            "high": "High Burnout"
        }[level]

    # REASONS

    reason = []

    suggestions = []

    if sleep < 6:

        reason.append("Low Sleep Hours")

        suggestions.append("Sleep minimum 7-8 hours")

    if work > 10:

        reason.append("High Work Hours")

        suggestions.append("Reduce work pressure")

    if screen > 8:

        reason.append("High Screen Time")

        suggestions.append("Reduce screen exposure")

    if activity < 2:

        reason.append("Low Physical Activity")

        suggestions.append("Exercise regularly")

    return render_template(

        'result.html',

        burnout=burnout,

        reason=reason,

        suggestions=suggestions
    )

if __name__ == '__main__':
    app.run(debug=True)