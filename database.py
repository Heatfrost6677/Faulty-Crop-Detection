import sqlite3
import hashlib
import datetime
import MySQLdb
from flask import session
from datetime import datetime
import matplotlib.pyplot as plt
import numpy as np
import argparse
import cv2
import os
import numpy as np
 
import os
 
import cv2
import pandas as pd
from sendmail import sendmail

 
 
 
 

def db_connect():
    _conn = MySQLdb.connect(host="localhost", user="root",
                            passwd="root", db="sakila")
    c = _conn.cursor()

    return c, _conn

# -------------------------------register-----------------------------------------------------------------
def user_reg(username, email,password, encryption_key, otp,file_data):
    try:
        c, conn = db_connect()
        sub ='Your key is '

        skey = encryption_key
        otp = str(otp)

        sendmail(skey,otp,email,sub)
        byte_text = file_data
        normal_text = byte_text.decode('utf-8')
        print(normal_text)
        print(username, password, email, encryption_key, otp,file_data)
        j = c.execute("insert into user (username,email,password, skey, otp,file_data) values ('"+username +
                      "','"+email+"','"+password+"','"+skey+"','"+otp+"','"+normal_text+"')")
        conn.commit()
        conn.close()
        print(j)
        return j
    except Exception as e:
        print(e)
        return(str(e))
    
     
# -------------------------------------Login --------------------------------------

import bcrypt
def user_loginact(username, password, skey, file_data):
    try:
        byte_text = file_data
        normal_text = byte_text.decode('utf-8')  # Decode file content

        c, conn = db_connect()

        # Fetch hashed password, skey, and file data using a parameterized query
        c.execute("SELECT password, skey, file_data FROM user WHERE username = %s", (username,))
        user_data = c.fetchone()

        if not user_data:
            conn.close()
            return 0  # User not found

        stored_hashed_password, stored_skey, stored_file_data = user_data

        # Verify password using bcrypt
        password_match = bcrypt.checkpw(password.encode('utf-8'), stored_hashed_password.encode('utf-8'))
        
        # Verify skey and file data
        skey_match = (skey == stored_skey)
        file_data_match = (normal_text == stored_file_data)

        if password_match and skey_match and file_data_match:
            conn.close()
            return 1  # Login successful
        else:
            print("Login Unsuccessful")
            conn.close()
            return 0  # Login failed

    except Exception as e:
        print("Error:", str(e))
        return 0


def otp_act(otp):
    try:
        c, conn = db_connect()  # Connect to database
        query = "SELECT * FROM user WHERE otp = %s"
        c.execute(query, (otp,))  # Ensure (otp,) is a tuple
        result = c.fetchone()

        conn.close()  # Close database connection

        if result:
            return 1  # OTP is correct
        else:
            return 0  # OTP is incorrect
    except Exception as e:
        print(e)
        return 0



  
if __name__ == "__main__":
    print(db_connect())
