
 **🎵 Music Recommendation System**

A machine-learning based music recommendation system built using **Python, Streamlit, and cosine similarity**.
This app recommends songs to users based on audio features and metadata such as genre, mood, tempo, and more.

---

 🚀 **Features**

* 🎧 Recommends songs based on similarity
* 📊 Uses cosine similarity on scaled features
* 🧠 Supports custom datasets (CSV format)
* 🔊 vedio playback inside the app
* 🎨 Simple and clean Streamlit UI
* ⚡ Fast, lightweight and easy to use

---

 📁 **Project Structure**

```
Music-Recommendation-System/
│── songs_dataset.csv
│── app.py
│── requirements.txt
│── README.md
└── assets/
```

---

 🛠 **Tech Stack**

* **Python**
* **Streamlit**
* **Pandas**
* **Scikit-learn**
* **NumPy**

---

## 📥 **Dataset Format (CSV)**

Your dataset must include at least:

| column_name  | description             |
| ------------ | ----------------------- |
| title        | Song name               |
| artist       | Singer / Composer       |
| genre        | Category / Mood         |
| danceability | Numeric feature         |
| energy       | Numeric feature         |
| valence      | Numeric feature         |
| tempo        | BPM                     |
| audio_url    | URL or local audio file |

You can add more features if needed.

---

 ▶️ **How to Run the Project**

 **1. Install Dependencies**

```
pip install -r requirements.txt
```

 **2. Run Streamlit**

```
streamlit run app.py
```

 **3. Open in Browser**

```
http://localhost:8501
```

---

 📦 **requirements.txt**

Make sure your requirements file includes:

```
streamlit
pandas
numpy
scikit-learn
pytube
```

 📄 **License**

This project is licensed under **MIT License**.
---
