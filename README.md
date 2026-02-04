# Smartphone Battery Health Prediction

End-to-end ML project for predicting smartphone battery health percentage using FastAPI and a web interface

![Preview image 1](img/1.png)
![Preview image 2](img/2.png)

## About the project

This project demonstrates the process of building a complete machine learning application. It starts from data exploration and model training in Jupyter Notebook and ends with a web application where users can get predictions based on input features. The goal is to predict the recommended action and the battery health percentage of a smartphone.

### Built with

- [Python](https://www.python.org/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [Scikit-learn](https://scikit-learn.org/)
- [Pandas](https://pandas.pydata.org/)
- [Jupyter Notebook](https://jupyter.org/)
- [uv](https://github.com/astral-sh/uv)

## How to run

1. Clone the repository and navigate into it.

```
git clone https://github.com/SimicekRyutaro/battery-health-prediction.git
cd battery-health-prediction
```

2. Install [uv](https://github.com/astral-sh/uv) Python package manager.

3. Install project dependencies.

```
uv sync
```

4. Launch Jupyter Lab and open `train_model.ipynb` in the left panel.

```
uv run jupyter lab
```

5. Run all cells to train and save models.

Menu bar -> Run -> Run All Cells

6. Run the web server.

```
uv run fastapi dev main.py
```

7. Open the app in your browser.

http://127.0.0.1:8000/


## File Structure

- **`train_model.ipynb`**: Jupyter Notebook for data preparation and model training. Multiple classifiers and regressors are tested, and the best-performing models are saved using Pickle.
- **`main.py`**: The main file for the FastAPI web application. It loads the trained models and serves the prediction endpoint.
- **`static/`**: Contains static files for the web interface.
    - `script.js`: Handles fetching predictions from the API without a page reload.
    - `style.css`: Provides the styling for the website.
    - `favicon.ico`: The website icon.
- **`templates/`**: Contains the `index.html` template for the web app.
- **`datasets/`**: Contains the CSV files used for model training.
