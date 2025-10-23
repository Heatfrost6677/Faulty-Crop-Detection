import os
import MySQLdb
from flask import Flask, session, url_for, redirect, render_template, request, abort, flash

from werkzeug.utils import secure_filename
import numpy as np
import joblib
import numpy as np
import tensorflow as tf
from flask import Flask, redirect, url_for, request, render_template
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras import models, layers 
from tensorflow.keras.preprocessing import image
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from PIL import Image
from database import *
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.preprocessing import image
from pathlib import Path
import joblib
import bcrypt


app = Flask(__name__)
app.secret_key='detection'
 
app.config['UPLOAD_FOLDER'] = 'static/uploads'



@app.route("/")
def home():
    return render_template("home.html")


@app.route("/registera")
def registera():
    return render_template("register.html")

@app.route("/logina")
def logina():
    return render_template("login.html")

@app.route("/predicta")
def predicta():
    return render_template("predict.html")


@app.route("/predictionoutputa")
def predictoutputa():
    return render_template("predictionoutput.html")

@app.route("/about")
def about():
    return render_template("about.html")

from flask import Flask, render_template, request, redirect, session, url_for, flash
from functools import wraps

app.secret_key = 'your_secret_key_here'  # Required for session

# Protect prediction route


from cryptography.fernet import Fernet
import os
import random
import string


# Ensure uploads directory exists
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Generate a random encryption key (alphabets + numbers)
def generate_key():
    chars = string.ascii_letters + string.digits  # A-Z, a-z, 0-9
    return ''.join(random.choice(chars) for _ in range(32))

# Generate a 6-digit OTP
def generate_otp():
    return ''.join(random.choice(string.digits) for _ in range(6))


def hash_password(password):
    salt = bcrypt.gensalt()  # Generate a salt
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)  # Hash the password
    return hashed_password.decode('utf-8')  # Convert to string before storing

@app.route("/register", methods=['POST', 'GET'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        file = request.files['file']  # Get uploaded file

        if file:
            file_data = file.read()  # Read file content
            
            # Generate encryption key & OTP
            encryption_key = generate_key()
            otp = generate_otp()
            
            # Generate Fernet key for encryption
            fernet_key = Fernet.generate_key()
            cipher = Fernet(fernet_key)
            encrypted_data = cipher.encrypt(file_data)

            # Save encrypted file
            encrypted_filename = "encrypted_" + file.filename
            encrypted_path = os.path.join(UPLOAD_FOLDER, encrypted_filename)
            with open(encrypted_path, "wb") as enc_file:
                enc_file.write(encrypted_data)

            password = hash_password(password)
            print(password)

            # Forward encrypted text, key, and OTP to user_reg method
            status = user_reg(username, email, password, encryption_key, otp, file_data)

            if status == 1:
                return render_template("login.html")
            else:
                return render_template("register.html", m1="Registration failed!")
    
    return render_template("register.html")
    

@app.route("/login", methods=['POST', 'GET'])

def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        skey = request.form['skey']
        file = request.files['file']  # Get the uploaded file

        if file:
            file_data = file.read()  # Read file content

            # Call user_loginact with the required parameters
            status = user_loginact(username, password, skey, file_data)

            print(status)

            if status == 1:
                return render_template("otp.html", m1="Success")
            else:
                return render_template("login.html", m1="Login Failed")

    return render_template("login.html")



@app.route("/otpact", methods=['POST', 'GET'])
def otpact():
    if request.method == 'POST':
        otp = request.form['otp']  # Get OTP

        # Validate OTP
        status = otp_act(otp)

        if status == 1:
            return render_template("menu.html", m1="Success")
        else:
            return render_template("otp.html", m1="Invalid OTP! Try Again")

    return render_template("otp.html")



             
app.static_folder = 'static'

    
# @app.route("/")
# def home():
#     return render_template("index.html")

@app.route('/logouta')
def logout():
    # Clear the session data
    session.clear()
    return redirect(url_for('logina'))
    
from flask import Flask, render_template, request, redirect, session, url_for, flash
from functools import wraps

app.secret_key = 'your_secret_key_here'  # Required for session



# Protect prediction route
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('logged_in'):
            flash("You need to log in first.")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Get the image file from the request
        model = load_model('./cnn_model.h5')
        svm_classifier = joblib.load('./svm_model.pkl')
        # Load the CNN model and SVM classifier
        scaler = joblib.load('./scaler.pkl')

        disease_info = {
            "Bacterial Spot Rot": "Bacterial spot rot is a disease that causes sunken, dark, and watery lesions on fruit surfaces. It can spread rapidly under warm and wet conditions.Avoid overhead irrigation, use disease-free seeds, practice crop rotation, and apply copper-based bactericides.",
            "Black Rot": "Black rot is a bacterial disease causing dark, V-shaped lesions on leaf margins and darkening of veins. It commonly affects cruciferous vegetables. Use certified disease-free seeds, avoid working with plants when wet, rotate crops, and apply preventive fungicides.",
            "Downy Mildew": "Downy mildew is a fungal-like disease that causes yellow to brown angular spots on leaves and a white to grey fuzzy growth on the undersides. Ensure good air circulation, avoid overcrowding, water plants early in the day, and apply appropriate fungicides when necessary.",
            "No Disease":"The plant appears healthy and free of any visible diseases or infections. Continue with good agricultural practices including proper watering, spacing, and timely monitoring to maintain crop health.",
            "Pepper_bell_Bacterial_Spot":"This bacterial disease causes dark, water-soaked lesions on pepper leaves and fruit, which may eventually lead to defoliation and fruit spots. Use resistant varieties, avoid overhead irrigation, rotate crops, and apply copper-based bactericides to prevent spread.",
            "Pepper_bell_healthy":"The bell pepper plant shows no signs of disease and is considered healthy. Maintain regular monitoring, proper irrigation, and avoid overcrowding to sustain healthy growth."
        }


        image_file = request.files['image']
        print("Received image file:", image_file)
        filename = secure_filename(image_file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image_file.save(file_path)
        image = Image.open(file_path)
        img = load_img(file_path, target_size=(256, 256))  # ✅ Match training size

        class_names = ['Bacterial Spot Rot', 'Black Rot', 'Downy Mildew', 'No Disease',
               'Pepper_bell_Bacterial_Spot', 'Pepper_bell_healthy']

        def predict_cnn_svm(img):
            img_array = tf.keras.preprocessing.image.img_to_array(img)
            img_array = tf.expand_dims(img_array, 0)
            features = model.predict(img_array)
            features = scaler.transform(features)
            prediction = svm_classifier.predict_proba(features)
            predicted_class = class_names[np.argmax(prediction[0])]
            confidence = round(100 * np.max(prediction[0]), 2)
            # return predicted_class, confidence        # Predict using the ensemble model
            return predicted_class

        predicted_class = str(predict_cnn_svm(img))
        info = disease_info.get(predicted_class, "No information available.") 
        
        print(f"Predicted class: {predicted_class}")

        return render_template('predictionoutput.html', prediction={'p':{predicted_class},'image':os.path.join(app.config['UPLOAD_FOLDER'], filename),'data':{info}})
if __name__ == "__main__":
    app.run(debug=True)
  
     