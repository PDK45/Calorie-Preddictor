# Calorie Predictor Application

## 1. Project Overview
The **Calorie Predictor** is a web-based machine learning application designed to estimate the number of calories burned based on the duration of exercise. Built with **Flask** and **Scikit-Learn**, it provides a simple and intuitive interface for users to input their exercise time and receive instant predictions. The application features a modern, responsive user interface with a glassmorphism design.

## 2. Key Features
-   **Real-time Prediction**: Instantly calculates calories burned using a pre-trained machine learning model.
-   **User-Friendly Interface**: Clean, modern design with a dark theme and glassmorphism effects.
-   **Responsive Design**: Works seamlessy on desktop and mobile devices.
-   **input Validation**: Ensures users enter valid numerical data.
-   **PythonAnywhere Deployment**: fully configured for cloud deployment.

## 3. Technology Stack
-   **Backend**: Python, Flask (Web Framework)
-   **Machine Learning**: Scikit-Learn (Linear Regression Model), Pandas, NumPy
-   **Frontend**: HTML5, CSS3 (Custom animations, Flexbox, Glassmorphism)
-   **Deployment**: PythonAnywhere (WSGI)

## 4. Project Structure
```
calorie_predictor/
│
├── app.py                # Main Flask application entry point
├── model.pkl             # Serialized Machine Learning model
├── train_model.py        # Script used to train and save the model
├── requirements.txt      # List of Python dependencies
├── create_deploy_zip.py  # Utility script for deployment packaging
│
├── static/
│   └── css/
│       └── style.css     # Custom stylesheets and animations
│
└── templates/
    └── index.html        # Main HTML template for the UI
```

## 5. How It Works
1.  **Input**: The user enters the duration of exercise (in minutes) into the web form.
2.  **Processing**: The frontend sends a POST request to the Flask backend.
3.  **Prediction**: The backend loads the `model.pkl` file and feeds the input into the Linear Regression model.
4.  **Output**: The model calculates the estimated calories burned, which is then rendered back to the user on the web page.

## 6. Setup & Installation
1.  **Clone/Download** the repository.
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run Locally**:
    ```bash
    python app.py
    ```
4.  **Access**: Open `http://127.0.0.1:5000` in your browser.
