# Project Development Procedure

## 1. Requirement Analysis
Defined the objective of the project: to build a web-based application that predicts calories burned based on the duration of exercise. Identified the necessary tools, including Python for logic, Scikit-Learn for machine learning, and Flask for web development.

## 2. Model Training
Developed a Machine Learning model using the **Linear Regression** algorithm. The model was trained on a dataset correlating exercise minutes with calories burned. After training, the model was serialized and saved as a `model.pkl` file using the `pickle` library for reuse.

## 3. Backend Implementation
Initialized a **Flask** web application (`app.py`). Configured the backend to load the pre-trained `model.pkl` file and defined routes (`/` for the home page and `/predict` for handling form submissions).

## 4. Frontend Structure
Created the user interface structure using **HTML5** (`templates/index.html`). Designed a form to accept user input (Exercise Minutes) and a display area to show the predicted results dynamically.

## 5. UI/UX Design
implemented a modern **CSS3** stylesheet (`static/css/style.css`). Applied a Glassmorphism design aesthetic with a gradient background, semi-transparent containers, and responsive layouts to enhance user experience.

## 6. Integration
Integrated the frontend and backend using the **Jinja2** templating engine. Connected the HTML form to the Flask `/predict` route, ensuring that user input is correctly passed to the model and the result is rendered back on the page.

## 7. Local Testing
Executed the application locally to verify functionality. Performed unit testing on the prediction logic and interface testing to ensure responsiveness and correct error handling across different browsers.

## 8. Deployment
Deployed the final application to the **PythonAnywhere** cloud platform. Uploaded the project files, installed dependencies via `requirements.txt`, configured the WSGI server, and set up static file mappings for the live web application.
