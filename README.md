# Movie Recommendation System 🎬

A content-based movie recommendation system that suggests movies based on their similarity to a user's selected favorite movie. The application is built using Python and features a clean, interactive user interface powered by Streamlit.

## 🌟 Features
- Recommends the top 5 most similar movies based on content (genres, keywords, cast, and crew).
- Processes and analyzes the TMDB 5000 Movies Dataset.
- Interactive web application using Streamlit.
- Text processing using NLTK (stemming) and CountVectorizer for feature extraction.

## 🛠️ Tech Stack
- **Language:** Python
- **Libraries:** Pandas, NumPy, Scikit-Learn, NLTK
- **Frontend/Framework:** Streamlit
- **Notebook:** Jupyter

## 🚀 Setup and Installation

Follow these steps to set up the project locally on your machine.

### 1. Clone the repository
```bash
git clone https://github.com/your-username/movie-recommendation-system.git
cd movie-recommendation-system
```

### 2. Install Dependencies
Make sure you have Python installed, then run the following command to install the required libraries:
```bash
pip install -r requirements.txt
```

### 3. Generate the Model Files (Important!)
Due to GitHub's file size limits, the `similarity.pkl` file (used to calculate movie distances) is not included in this repository. **You must generate it yourself by running the provided Jupyter Notebook:**
1. Open terminal and start Jupyter:
   ```bash
   jupyter notebook
   ```
2. Open `model.ipynb` and run all the cells.
3. Once finished, ensure that `movies.pkl` and `similarity.pkl` have been generated in your project directory.

### 4. Run the Application
Start the Streamlit deployment server with the following command:
```bash
streamlit run app2.py
```
A new tab will automatically open in your default browser at `http://localhost:8501`.

## 📂 Dataset
The project utilizes the [TMDB 5000 Movie Dataset](https://www.kaggle.com/tmdb/tmdb-movie-metadata). The `tmdb_5000_movies.csv` and `tmdb_5000_credits.csv` files are included to allow for easy model training without needing to download external files.
