# import streamlit as st
# import numpy as np
# import cv2
# import pandas as pd
# from tensorflow.keras.models import load_model
# from tensorflow.keras.preprocessing import image
# from datetime import datetime
# from streamlit_option_menu import option_menu
# import os

# # ------------------------ LOAD MODEL ------------------------
# model = load_model("model/blood_model.h5")
# blood_labels = ['A+','A-','B+','B-','O+','O-','AB+','AB-']

# # ------------------------ HELPER FUNCTIONS ------------------------
# # Fingerprint Quality Enhancement
# def enhance_fingerprint(img):
#     grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#     blur = cv2.GaussianBlur(grey, (5,5), 0)
#     sharpen = cv2.addWeighted(grey, 1.5, blur, -0.5, 0)
#     return sharpen

# # Predict Blood Group
# def predict_blood(img):
#     img = cv2.resize(img,(150,150))
#     img = img/255
#     img = np.expand_dims(img,axis=0)
#     pred = model.predict(img)
#     index = np.argmax(pred)
#     confidence = pred[0][index] * 100
#     return blood_labels[index], round(confidence,2)

# # Ensure records.csv exists
# if not os.path.exists("records.csv"):
#     pd.DataFrame(columns=["Name","Age","Gender","Blood Group","Confidence","DateTime"]).to_csv("records.csv", index=False)

# # ------------------------ UI Styling ------------------------
# st.markdown("""
#     <style>
#     .big-font { font-size:40px !important; color:#FF4B4B; }
#     </style>
# """, unsafe_allow_html=True)

# # ------------------------ MENU ------------------------
# selected = option_menu(
#     menu_title="Blood Group Detection",
#     options=["Scan Fingerprint","Record Table"],
#     icons=["fingerprint","table"],
#     menu_icon="cast",
#     default_index=0,
#     orientation="horizontal"
# )

# # ------------------------ SCAN PAGE ------------------------
# if selected == "Scan Fingerprint":
#     st.markdown('<p class="big-font">🩸 Blood Group Prediction</p>', unsafe_allow_html=True)

#     name = st.text_input("Enter Your Name")
#     age = st.number_input("Enter Age", min_value=1)
#     gender = st.selectbox("Select Gender", ["Male","Female","Other"])

#     # Choice: Upload or Live Scan
#     option = st.radio("Choose Input Method:", ["Upload Image", "Live Camera Scan"])
#     img = None

#     # -------- Upload Option --------
#     if option == "Upload Image":
#         file = st.file_uploader("Upload Fingerprint", type=["jpg","png","bmp"])
#         if file:
#             img = cv2.imdecode(np.frombuffer(file.read(), np.uint8), cv2.IMREAD_COLOR)
#             st.image(img, caption="Uploaded Fingerprint", use_column_width=True)

#     # -------- Live Camera Scan Option --------
#     if option == "Live Camera Scan":
#         camera_file = st.camera_input("Place your finger on scanner area")
#         if camera_file:
#             bytes_data = camera_file.read()
#             np_img = np.frombuffer(bytes_data, np.uint8)
#             img = cv2.imdecode(np_img, cv2.IMREAD_COLOR)
#             st.image(img, caption="...", use_container_width=True)


#     # -------- Predict Button --------
#     if st.button("Predict"):
#         if img is not None:
#             # Enhance Fingerprint
#             enhanced = enhance_fingerprint(img)
#             st.image(enhanced, caption="Enhanced Fingerprint", use_column_width=True)
            

#             # Predict Blood Group
#             result, conf = predict_blood(img)
#             st.success(f"Predicted Blood Group: {result}")
#             st.info(f"Confidence: {conf}%")

#             # Save Record
#             data = pd.read_csv("records.csv")
#             new = {
#                 "Name": name,
#                 "Age": age,
#                 "Gender": gender,
#                 "Blood Group": result,
#                 "Confidence": conf,
#                 "DateTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#             }
#             data = pd.concat([data, pd.DataFrame([new])], ignore_index=True)
#             data.to_csv("records.csv", index=False)
#         else:
#             st.error("Please upload or capture a fingerprint first!")

# # ------------------------ RECORD TABLE PAGE ------------------------
# elif selected == "Record Table":
#     st.header("📑 Stored Records Table")
#     data = pd.read_csv("records.csv")
#     st.dataframe(data)






import streamlit as st
import numpy as np
import cv2
import pandas as pd
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from datetime import datetime
from streamlit_option_menu import option_menu
import os

# ------------------------ LOAD MODEL ------------------------
model = load_model("model/blood_model.h5")
blood_labels = ['A+','A-','B+','B-','O+','O-','AB+','AB-']

# ------------------------ HELPER FUNCTIONS ------------------------
# Fingerprint Quality Enhancement
def enhance_fingerprint(img):
    grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(grey, (5,5), 0)
    sharpen = cv2.addWeighted(grey, 1.5, blur, -0.5, 0)
    return sharpen

# Predict Blood Group
def predict_blood(img):
    img = cv2.resize(img,(150,150))
    img = img/255
    img = np.expand_dims(img,axis=0)
    pred = model.predict(img)
    index = np.argmax(pred)
    confidence = pred[0][index] * 100
    return blood_labels[index], round(confidence,2)

# Ensure records.csv exists
if not os.path.exists("records.csv"):
    pd.DataFrame(columns=["Name","Age","Gender","Blood Group","Confidence","DateTime"]).to_csv("records.csv", index=False)

# ------------------------ UI Styling ------------------------
st.markdown("""
    <style>
    .big-font { font-size:40px !important; color:#FF4B4B; }
    .info-box {background-color:#f0f2f6; padding:10px; border-radius:10px;}
    </style>
""", unsafe_allow_html=True)

# ------------------------ MENU ------------------------
selected = option_menu(
    menu_title="Blood Group Detection",
    options=["Scan Fingerprint","Record Table"],
    icons=["fingerprint","table"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal"
)

# ------------------------ SCAN PAGE ------------------------
if selected == "Scan Fingerprint":
    st.markdown('<p class="big-font">🩸 Blood Group Prediction</p>', unsafe_allow_html=True)

    # User Info
    with st.container():
        name = st.text_input("Enter Your Name")
        age = st.number_input("Enter Age", min_value=1)
        gender = st.selectbox("Select Gender", ["Male","Female","Other"])

    # Choice: Upload or Live Scan
    option = st.radio("Choose Input Method:", ["Upload Image", "Live Camera Scan"])
    img = None

    # -------- Upload Option --------
    if option == "Upload Image":
        file = st.file_uploader("Upload Fingerprint", type=["jpg","png", "bmp"])
        if file:
            img = cv2.imdecode(np.frombuffer(file.read(), np.uint8), cv2.IMREAD_COLOR)

    # -------- Live Camera Scan Option --------
    if option == "Live Camera Scan":
        camera_file = st.camera_input("Place your finger on scanner area")
        if camera_file:
            bytes_data = camera_file.read()
            np_img = np.frombuffer(bytes_data, np.uint8)
            img = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    # -------- Predict Button --------
    if st.button("Predict"):
        if img is not None:
            # Enhance Fingerprint (for model, but not displayed)
            enhanced = enhance_fingerprint(img)

            # Model Prediction
            result, conf = predict_blood(img)

            # -------- Display User Info & Result --------
            st.markdown('<div class="info-box">', unsafe_allow_html=True)
            st.write(f"**👤 Name:** {name}")
            st.write(f"**🎂 Age:** {age}")
            st.write(f"**⚥ Gender:** {gender}")
            st.write(f"**🩸 Predicted Blood Group:** {result}")
            st.write(f"**🔍 Confidence:** {conf}%")
            st.markdown('</div>', unsafe_allow_html=True)

            # Save Record
            data = pd.read_csv("records.csv")
            new = {
                "Name": name,
                "Age": age,
                "Gender": gender,
                "Blood Group": result,
                "Confidence": conf,
                "DateTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            data = pd.concat([data, pd.DataFrame([new])], ignore_index=True)
            data.to_csv("records.csv", index=False)
        else:
            st.error("Please upload or capture a fingerprint first!")

# ------------------------ RECORD TABLE PAGE ------------------------
elif selected == "Record Table":
    st.header("📑 Stored Records Table")
    data = pd.read_csv("records.csv")
    st.dataframe(data)

