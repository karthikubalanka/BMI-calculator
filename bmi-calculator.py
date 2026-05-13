from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """

<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Smart BMI Health Tracker</title>

    <style>

        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
        }

        body{
            font-family: Arial, sans-serif;
            min-height:100vh;

            display:flex;
            justify-content:center;
            align-items:center;

            background: linear-gradient(135deg,#4facfe,#00f2fe);

            padding:20px;
        }

        .card{

            width:100%;
            max-width:500px;

            background:white;

            padding:30px;

            border-radius:25px;

            box-shadow:0 10px 30px rgba(0,0,0,0.2);

            animation:fadeIn 1s ease;
        }

        h1{
            text-align:center;
            color:#222;
            margin-bottom:10px;
        }

        .subtitle{
            text-align:center;
            color:gray;
            margin-bottom:25px;
        }

        .input-box{
            margin-bottom:20px;
        }

        label{
            display:block;
            margin-bottom:8px;
            font-weight:bold;
            color:#333;
        }

        input{
            width:100%;
            padding:14px;

            border:1px solid #ccc;
            border-radius:12px;

            font-size:16px;

            transition:0.3s;
        }

        input:focus{
            border-color:#007bff;
            outline:none;
            box-shadow:0 0 8px rgba(0,123,255,0.3);
        }

        button{

            width:100%;
            padding:14px;

            border:none;
            border-radius:12px;

            background:#007bff;
            color:white;

            font-size:16px;
            font-weight:bold;

            cursor:pointer;

            transition:0.3s;
        }

        button:hover{
            background:#0056b3;
            transform:scale(1.03);
        }

        .result{

            margin-top:25px;

            padding:20px;

            border-radius:15px;

            animation:fadeIn 0.8s ease;
        }

        .result h2{
            margin-bottom:10px;
        }

        .underweight{
            background:#fff3cd;
            color:#856404;
        }

        .normal{
            background:#d4edda;
            color:#155724;
        }

        .overweight{
            background:#ffeeba;
            color:#856404;
        }

        .obese{
            background:#f8d7da;
            color:#721c24;
        }

        pre{
            white-space: pre-wrap;
            font-family: Arial, sans-serif;
            line-height:1.6;
            margin-top:15px;
        }

        @keyframes fadeIn{

            from{
                opacity:0;
                transform:translateY(20px);
            }

            to{
                opacity:1;
                transform:translateY(0);
            }
        }

        @media(max-width:600px){

            .card{
                padding:20px;
            }

            h1{
                font-size:28px;
            }
        }

    </style>

</head>

<body>

    <div class="card">

        <h1>Smart BMI Health Tracker</h1>

        <p class="subtitle">
            AI-Based BMI & Diet Recommendation System
        </p>

        <form method="POST">

            <div class="input-box">

                <label>Height (cm)</label>

                <input
                    type="number"
                    name="height"
                    placeholder="Enter your height"
                    required
                >

            </div>

            <div class="input-box">

                <label>Weight (kg)</label>

                <input
                    type="number"
                    name="weight"
                    placeholder="Enter your weight"
                    required
                >

            </div>

            <button type="submit">
                Calculate BMI
            </button>

        </form>

        {% if bmi %}

        <div class="result {{ color_class }}">

            <h2>Your BMI: {{ bmi }}</h2>

            <h3>Category: {{ category }}</h3>

            <pre>{{ tip }}</pre>

        </div>

        {% endif %}

    </div>

</body>

</html>

"""

@app.route("/", methods=["GET", "POST"])

def home():

    bmi = None
    category = ""
    tip = ""
    color_class = ""

    if request.method == "POST":

        height = float(request.form["height"])
        weight = float(request.form["weight"])

        height_m = height / 100

        bmi = round(weight / (height_m ** 2), 2)

        # Underweight
        if bmi < 18.5:

            category = "Underweight"
            color_class = "underweight"

            tip = """
🍽️ AI Health Suggestion:

Your body weight is lower than the recommended range.

✅ Recommended Foods:
• Eggs
• Banana
• Peanut butter
• Milk and curd
• Rice and potatoes
• Dry fruits and nuts
• Chicken and fish

💪 Health Tips:
• Eat 5-6 small meals daily
• Increase protein intake
• Sleep at least 7-8 hours
• Start light strength workouts

🚰 Drink enough water daily.
"""

        # Normal Weight
        elif bmi < 25:

            category = "Normal weight"
            color_class = "normal"

            tip = """
🥗 AI Health Suggestion:

Great! Your BMI is in the healthy range.

✅ Recommended Foods:
• Green vegetables
• Fruits
• Whole grains
• Protein-rich foods
• Milk and yogurt

🏃 Maintenance Tips:
• Exercise 30 minutes daily
• Avoid too much junk food
• Stay hydrated
• Maintain good sleep routine

❤️ Keep maintaining your healthy lifestyle.
"""

        # Overweight
        elif bmi < 30:

            category = "Overweight"
            color_class = "overweight"

            tip = """
⚠️ AI Health Suggestion:

Your BMI indicates overweight condition.

✅ Recommended Diet:
• Salads and vegetables
• Oats and brown rice
• Fruits with low sugar
• Boiled eggs
• Grilled chicken

❌ Avoid:
• Soft drinks
• Fried foods
• Bakery items
• Excess sugar

🏃 Fitness Tips:
• Walk 8,000-10,000 steps daily
• Do cardio workouts
• Drink more water
• Reduce late-night eating
"""

        # Obese
        else:

            category = "Obese"
            color_class = "obese"

            tip = """
🚨 AI Health Suggestion:

Your BMI is in the obesity range.

✅ Recommended Diet:
• High-fiber vegetables
• Protein-rich foods
• Low-calorie meals
• Soups and salads
• Green tea

❌ Strictly Reduce:
• Fast food
• Sugary drinks
• Oily foods
• Processed snacks

🏃 Health Recommendations:
• Daily walking and exercise
• Follow calorie deficit diet
• Maintain proper sleep
• Consult a doctor or nutritionist if needed

❤️ Small daily improvements create big results.
"""

    return render_template_string(
        HTML,
        bmi=bmi,
        category=category,
        tip=tip,
        color_class=color_class
    )

if __name__ == "__main__":
    app.run(debug=True)