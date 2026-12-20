# 🎬 Movie Recommendation System

A content-based Movie Recommendation System built using **Python and Streamlit** that helps users discover movies based on their interests. The system analyzes movie information and recommends the top 10 movies with similar content.

## 📌 Project Overview

Finding movies that match our interests can be difficult when there are thousands of movies available. This project solves this problem using a content-based filtering technique.

It uses movie metadata, including genres, keywords, cast, crew, and movie overview, to identify similarities between movies and recommend relevant results.

## ✨ Features

- **Movie Recommendations:** Suggests the top 10 movies similar to the selected movie.
- **Content-Based Filtering:** Recommends movies based on their content and characteristics.
- **Similarity Calculation:** Uses cosine similarity to measure the similarity between movies.
- **Interactive Interface:** Provides a simple and user-friendly interface using Streamlit.
- **Movie Dataset:** Uses the TMDB 5000 Movies and Credits datasets.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Pandas | Data processing and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Feature extraction and similarity calculation |
| Pickle | Saving and loading the trained recommendation data |
| TMDB Dataset | Movie information and credits |

## 📂 Project Structure

```text
Movie-Recommendation-System/
│
├── app.py
├── movie_data.pkl
├── Movie_Recommendation_System.ipynb
├── tmdb_5000_movies.csv
├── tmdb_5000_credits.csv
├── requirements.txt
├── .gitignore
├── .gitattributes
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/anaghaas-us/movie-recommendation-system.git
```

### 2. Navigate to the project directory

```bash
cd movie-recommendation-system
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install the required libraries

```bash
pip install streamlit pandas numpy scikit-learn
```

If a `requirements.txt` file is available, you can instead run:

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 📊 Dataset

This project uses the following datasets:

- **TMDB 5000 Movies Dataset:** Contains movie details such as title, genres, overview, keywords, and other metadata.
- **TMDB 5000 Credits Dataset:** Contains information about movie cast and crew.

The datasets are used to process movie features and calculate similarities.

## 🧠 How It Works

1. Load the movie and credits datasets.
2. Combine relevant movie information.
3. Perform data preprocessing and feature extraction.
4. Create a movie feature representation.
5. Calculate cosine similarity between movies.
6. Identify the most similar movies.
7. Display the top 10 recommendations through the Streamlit interface.

## 🔮 Future Improvements

- Display movie posters and additional movie details.
- Integrate the TMDB API for real-time movie information.
- Add user ratings and reviews.
- Improve recommendations using collaborative filtering.
- Add advanced search and filtering options.

## 👩‍💻 Author

**Anagha A S**

GitHub: [anaghaas-us](https://github.com/anaghaas-us)

## 📜 License

This project is developed for educational and learning purposes.