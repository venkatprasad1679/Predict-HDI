# 🌍 Human Development Index (HDI) Prediction System

A Machine Learning web application that predicts the **Human Development Index (HDI)** using **Linear Regression** and **Flask**. Users can enter socio-economic indicators to estimate the HDI value and identify the country's development category.

---

## 📌 Project Overview

The Human Development Index (HDI) is a statistical measure used to evaluate the overall development of a country based on key indicators such as:

- 🏥 Life Expectancy
- 🎓 Education Index
- 💰 Gross National Income (GNI) per Capita

This project uses a trained **Linear Regression** model to predict HDI values based on user input.

---

## 🚀 Features

- Predict HDI using Machine Learning
- User-friendly Flask web interface
- Instant prediction results
- Clean and responsive UI
- Lightweight and easy to use
- Simple deployment on local machine

---

## 🛠️ Technologies Used

- Python 3.x
- Flask
- Scikit-learn
- Pandas
- NumPy
- HTML5
- CSS3
- Pickle

---

## 📂 Project Structure

```
Predict-HDI-main/
│
├── app.py                  # Flask application
├── HDI.pkl                 # Trained Machine Learning model
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   └── result.css
│   └── images/
│       └── background.jpg
│
├── screenshots/
│   ├── home.png
│   └── predict.png
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/Predict-HDI.git
```

### 2. Navigate to Project

```bash
cd Predict-HDI
```

### 3. Install Required Libraries

```bash
pip install flask pandas numpy scikit-learn
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open Browser

```
http://127.0.0.1:5000/
```

---

## 📊 Input Parameters

The application accepts the following inputs:

- Life Expectancy
- Education Index
- Gross National Income (GNI) per Capita

---

## 📈 Output

The system predicts:

- HDI Value
- Development Category
  - Very High Human Development
  - High Human Development
  - Medium Human Development
  - Low Human Development

---

## 📷 Screenshots

### 🏠 Home Page

![Home Page](screenshots/home.png)

### 📊 Prediction Result

![Prediction Page](screenshots/predict.png)

---

## 🎯 Future Enhancements

- Support multiple Machine Learning algorithms
- Graphical visualization of predictions
- User authentication
- Database integration
- Cloud deployment
- Model performance comparison

---

## 👨‍💻 Author

**Venkata Prasad Kamasani**

- Python Full Stack Developer
- Computer Science Engineering Graduate

GitHub:
https://github.com/venkatprasad1679

LinkedIn:
https://www.linkedin.com/in/venkata-prasad-kamasani-92078a323

---

## 📜 License

This project is developed for educational and learning purposes.