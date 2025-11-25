from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("menu.html")

@app.route("/membership")
def membership():
    memberships = [
        {"type": "SINGLE", "Monthly": "RM200.00", "3 Months": "RM580.00", "6 Months": "RM990.00", "1 Year": "RM1900.00"},
        {"type": "DOUBLE (MAX 2 PPL.)", "Monthly": "RM330.00", "3 Months": "RM1040.00", "6 Months": "RM1440.00", "1 Year": "RM2950.00"},
        {"type": "FAMILY (MAX 4 PPL.)", "Monthly": "RM480.00", "3 Months": "RM1550.00", "6 Months": "RM2070.00", "1 Year": "RM4290.00"},
        {"type": "WALK-IN", "Mon–Fri Adult": "RM40.00", "Mon–Fri Child (Below 18)": "RM10.00", "Sat–Sun Adult": "RM60.00", "Sat–Sun Child (Below 18)": "RM15.00"}
    ]
    return render_template("membership.html", memberships=memberships)

@app.route("/trainers")
def trainers():
    trainers = [
        {"name": "ALI BIN ABU", "age": "27", "exp": "3 years", "skill": "Strength Training", "price": "RM120.00"},
        {"name": "KIMBERLY FONG HUI YI", "age": "30", "exp": "5 years", "skill": "Pilates & Flexibility", "price": "RM150.00"},
        {"name": "JONATHAN EDELWIES", "age": "36", "exp": "6 years", "skill": "Weight Loss & Nutrition", "price": "RM180.00"},
        {"name": "NORIAN NATASYA BINTI YUSUF", "age": "24", "exp": "11 months", "skill": "Yoga & Weight Lifting", "price": "RM100.00"},
        {"name": "DEVESH KUMAR A/L CHAKRAPANI", "age": "32", "exp": "2 years", "skill": "Cardiovascular Training", "price": "RM130.00"},
    ]
    return render_template("trainers.html", trainers=trainers)

@app.route("/member_register", methods=["GET", "POST"])
def member_register():
    if request.method == "POST":
        # Normally handle form data and payment verification here
        return redirect(url_for("success", type="member"))
    return render_template("member_register.html")

@app.route("/trainer_register", methods=["GET", "POST"])
def trainer_register():
    if request.method == "POST":
        # Handle form data and payment verification here
        return redirect(url_for("success", type="trainer"))
    return render_template("trainer_register.html")

@app.route("/payment/<user_type>", methods=["GET", "POST"])
def payment(user_type):
    amount = "RM200.00" if user_type == "member" else "RM150.00"
    if request.method == "POST":
        return redirect(url_for("success", type=user_type))
    return render_template("payment.html", user_type=user_type, amount=amount)

@app.route("/success/<type>")
def success(type):
    msg = "Member registration successful! Please await your confirmation email." if type == "member" \
        else "Trainer registration successful! Please await your confirmation email."
    return render_template("success.html", message=msg)

if __name__ == "__main__":
    app.run(debug=True)