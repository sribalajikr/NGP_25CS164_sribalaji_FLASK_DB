from flask import Flask, render_template, request
from flask_migrate import Migrate
from models import db, Electricity

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/electricity'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)


@app.route('/')
def home():
    return render_template("ELECTRONICS.html")


@app.route('/submit', methods=['POST'])
def submit():

    customer_name = request.form.get("customer_name")
    adhar_number = request.form.get("adhar_number")
    consumer_number = request.form.get("consumer_number")
    mobile_number = request.form.get("mobile_number")
    address1 = request.form.get("address1")
    city = request.form.get("city")
    state = request.form.get("state")
    pincode = request.form.get("pincode")
    gender = request.form.get("gender")
    meter_number = request.form.get("meter_number")
    connection_type = request.form.get("connection_type")
    email = request.form.get("email")
    description = request.form.get("description")

    
    customer = Electricity(
        customer_name=customer_name,
        adhar_number=adhar_number,
        consumer_number=consumer_number,
        mobile_number=mobile_number,
        address1=address1,
        city=city,
        state=state,
        pincode=pincode,
        gender=gender,
        meter_number=meter_number,
        connection_type=connection_type,
        email=email,
        description=description,
    )

    db.session.add(customer)
    db.session.commit()

    return render_template(
        "result.html",
        customer_name=customer_name,
        adhar_number=adhar_number,
        consumer_number=consumer_number,
        mobile_number=mobile_number,
        address1=address1,
        city=city,
        state=state,
        pincode=pincode,
        gender=gender,
        meter_number=meter_number,
        connection_type=connection_type,
        email=email,
        description=description
    )
@app.route('/tabledata')
def tabledata():
    customers = Electricity.query.all()
    return render_template("tabledata.html", customers=customers)


if __name__ == "__main__":
    app.run(debug=True)