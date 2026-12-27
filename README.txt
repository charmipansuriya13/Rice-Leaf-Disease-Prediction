RICE LEAF DISEASE DETECTION WEBSITE
===================================

FILES
-----
app.py                         Streamlit website
requirements.txt               Required Python packages
Rice_Leaf_Disease_Model.keras  Your trained model (copy this file here)

IMPORTANT: The trained model was not included in this package because it was
not available in the uploaded files when this website folder was created.
Copy your saved Rice_Leaf_Disease_Model.keras into this folder.

RUN ON WINDOWS
--------------
1. Extract this ZIP file.
2. Copy Rice_Leaf_Disease_Model.keras into the extracted folder.
3. Open Anaconda Prompt or Command Prompt in this folder.
4. Install dependencies:

   pip install -r requirements.txt

5. Start the website:

   streamlit run app.py

6. Open the local address shown in the terminal (usually http://localhost:8501).

MODEL CLASSES
-------------
- Bacterial Leaf Blight
- Brown Spot
- Leaf Smut

PREPROCESSING
-------------
The app resizes images to 224x224 while preserving aspect ratio, pads with
white, and scales pixel values to [0, 1], matching the notebook pipeline.

NOTE
----
This is an educational project prototype, not a replacement for diagnosis
by an agricultural expert.
