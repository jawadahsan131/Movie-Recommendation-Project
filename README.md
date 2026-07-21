# Movie Recommendation System with TMDB Integration

A Python-based machine learning application that recommends movies based on user preferences using content-based filtering and data from TMDB.

---

## 📂 Project Structure

*   **app.py**: The main web application file (likely built with Streamlit or Flask) to run the user interface.
*   **movie_recommendation_system.ipynb**: The Jupyter Notebook used for data preprocessing, exploration, and model building.
*   **movies_dict.pkl**: A serialized pickle file containing the processed movie dataset dictionary.
*   **similarity.pkl**: A serialized pickle file containing the calculated cosine similarity matrix used for recommendations.
*   **requirements.txt**: The list of Python libraries required to run this project.
*   **tmdb_5000_movies.csv & tmdb_5000_credits.csv**: The raw datasets containing movie details, cast, crew, and metadata.

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com
cd movie-recommendation-system
```

### 2. Install dependencies
Make sure you have Python installed, then install the required packages:
```bash
pip install -r requirements.txt
```

### 3. Run the application
Launch the web interface using Python:
```bash
python app.py
```
*(Note: If this app uses Streamlit, run it using `streamlit run app.py` instead).*
