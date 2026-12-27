# 🌿 Rice Leaf Disease Prediction Using Deep Learning

## 📌 Project Overview

Rice Leaf Disease Prediction is a Deep Learning-based image classification project that identifies rice leaf diseases using **Convolutional Neural Networks (CNN)** and **Transfer Learning (MobileNetV2)**.

The system allows users to upload an image of a rice leaf and predicts the disease category automatically. A Streamlit web application provides a simple interface for making predictions.

The main objective is to help identify rice leaf diseases early and support better crop health management.

## 🎯 Objectives

- Detect rice leaf diseases using image classification.
- Develop a CNN-based disease prediction model.
- Improve prediction performance using MobileNetV2.
- Apply image preprocessing and data augmentation.
- Evaluate models using different performance metrics.
- Build an interactive web application for disease prediction.

## 🦠 Disease Categories

The model identifies three types of rice leaf diseases:

| Disease | Description |
|---|---|
| Bacterial Leaf Blight | Causes yellowish lesions and drying of leaves. |
| Brown Spot | Produces brown spots on rice leaves. |
| Leaf Smut | Causes dark spots and lesions on leaves. |

## 📂 Dataset Information

The dataset contains **120 rice leaf images** divided into three categories.

| Disease Class | Images |
|---|---:|
| Bacterial Leaf Blight | 40 |
| Brown Spot | 40 |
| Leaf Smut | 40 |
| **Total** | **120** |

Dataset split:
- Training and testing: 80:20
- Validation: 20% of the training data.

## ⚙️ Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- OpenCV
- Scikit-learn
- TensorFlow / Keras
- Streamlit

## 🧠 Machine Learning Workflow

1. **Data Collection:** Collected rice leaf images belonging to three disease categories.
2. **Data Cleaning:** Checked image validity and identified duplicate images.
3. **Image Resizing:** Resized images to 224 × 224 pixels.
4. **Normalization:** Scaled pixel values for model training.
5. **Label Encoding:** Converted disease categories into numerical labels.
6. **Data Augmentation:** Applied rotation, zoom, horizontal flipping, width shifting and height shifting.
7. **Feature Extraction:** Extracted important image features such as edges, textures, colours and disease patterns.
8. **Model Training:** Developed a basic CNN model.
9. **Model Improvement:** Used pretrained MobileNetV2 with ImageNet weights and fine-tuning.
10. **Model Evaluation:** Evaluated performance using accuracy, precision, recall, F1-score and confusion matrix.
11. **Explainable AI:** Used Grad-CAM to visualize important image regions influencing predictions.
12. **Deployment:** Saved the trained model in `.keras` format and developed a Streamlit application.

## 📊 Model Performance

Two models were implemented and compared.

| Evaluation Metrics | Basic CNN | Improved MobileNetV2 |
|---|---:|---:|
| Accuracy | 50.00% | **83.33%** |
| Precision | 0.3833 | **0.8519** |
| Recall | 0.5000 | **0.8333** |
| F1-Score | 0.4239 | **0.8347** |
| Loss | 0.8758 | **0.5225** |

**Best Model:** Improved MobileNetV2

MobileNetV2 achieved better performance than the basic CNN model and was selected for the final prediction system.

*Note: These results are based on a small dataset of 120 images. Further testing with a larger and more diverse dataset is recommended.*

## 🖥️ Web Application

The project includes a Streamlit-based web application.

**Application Features:**
- Upload a rice leaf image.
- Automatically process the uploaded image.
- Predict the disease category.
- Display the prediction result and confidence.

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/charmipansuriya13/Rice-Leaf-Disease-Prediction.git
```

### 2. Open the Project Folder

```bash
cd Rice-Leaf-Disease-Prediction
```

### 3. Install Required Libraries

```bash
pip install numpy pandas matplotlib seaborn opencv-python scikit-learn tensorflow streamlit pillow
```

### 4. Run the Application

```bash
python -m streamlit run app.py
```

### 5. Upload an Image

Open the Streamlit application in your browser, upload a rice leaf image and view the predicted disease.

## 📁 Project Structure

```text
Rice-Leaf-Disease-Prediction/
│
├── dataset/
│   ├── Bacterial leaf blight/
│   ├── Brown spot/
│   └── Leaf smut/
│
├── app.py
├── RiceLeafDiseasePred.ipynb
├── Rice_Leaf_Disease_Model.keras
├── requirements.txt
└── README.md
```

*Note: Adjust the folder structure above according to the actual files uploaded to the repository.*

## 🔮 Future Improvements

- Increase the dataset size for better generalization.
- Add more rice leaf disease categories.
- Improve prediction accuracy.
- Deploy the application online.
- Add disease prevention and treatment recommendations.

## 👩‍💻 Author

**Charmi Pansuriya**

GitHub: [@charmipansuriya13](https://github.com/charmipansuriya13)

## ⭐ Conclusion

This project demonstrates how Deep Learning and Transfer Learning can be used to identify rice leaf diseases through image classification. The improved MobileNetV2 model provides better performance than the basic CNN model, while the Streamlit application makes disease prediction simple and accessible.
