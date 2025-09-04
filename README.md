# ♻ Waste Classification App

This project is a Deep Learning-based **Waste Classification App** built using **TensorFlow/Keras** and **Streamlit**.  
It classifies uploaded images of waste into two categories:
- **Organic**
- **Recyclable**

---

## 📂 Project Structure

├── model.ipynb # Jupyter Notebook used for training the CNN model
├── streamlit_app.py # Streamlit web application
├── waste_model.h5 # Trained model (generated after training, not included in repo by default)
├── requirements.txt # Python dependencies
├── README.md # Project documentation
├── .gitignore # Ignored files for git


---

## ⚙️ Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/ridham1404/Waste-classification
   cd waste-classification-app

bash

python -m venv venv
source venv/bin/activate   # (Linux/Mac)
venv\Scripts\activate      # (Windows)

install dependencies:
pip install -r requirements.txt

Run the Streamlit App:
streamlit run streamlit_app.py

Upload an image of waste, and the app will classify it as Organic or Recyclable.
