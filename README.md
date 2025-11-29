
# 📘 Language Detection & Classification (ML + Flask)

This project is a full-stack **language detection and classification system** built using:

* **Machine Learning (TF-IDF + Naive Bayes)**
* **Flask**
* **langdetect**
* **Interactive web UI**

It predicts the language of any input text using both:

1. Your trained ML model (from your dataset)
2. `langdetect` script-level detection
3. A smart override rule to improve accuracy for similar languages (Kannada, Telugu, Tamil)

The UI is modern, responsive, and includes example chips, animations, and a clean dark theme.

---

## 🚀 Features

### 🔤 Language Classification

* Trains on your dataset (`cleaned_dataset1.csv`)
* Supports English, Hindi, Tamil, Telugu, Kannada
* Easily extendable

### 🧠 Hybrid Detection Logic

* Combines ML classifier + langdetect
* Override logic fixes misclassifications (especially Kannada ↔ Telugu)

### 💻 Modern UI

* Responsive dark theme
* Example text chips
* Animated detect button with loader
* Clean result panel with:

  * Final label
  * Raw model label
  * langdetect code
  * Whether override was used

### 📦 Tech Stack

* Python
* Flask
* scikit-learn
* langdetect
* HTML/CSS/JS
* Responsive UI design

---

# 📂 Project Structure

```
Text-Classification/
│
├── app.py
├── train_model.py
├── requirements.txt
│
├── data/
│   └── cleaned_dataset1.csv          # Your dataset
│
├── models/
│   └── text_classification_model.pkl # Auto generated
│
├── templates/
│   └── index.html                    # Web UI
│
└── static/
    ├── styles.css
    └── scripts.js
```

---

# 🔧 Setup Instructions

## 1️⃣ Create Virtual Environment

```bash
cd Text-Classification
python -m venv venv
venv\Scripts\activate  # Windows
```

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

## 3️⃣ Train the Model

Make sure your dataset is placed in:

```
Text-Classification/data/cleaned_dataset1.csv
```

Then run:

```bash
python train_model.py
```

This will create:

```
models/text_classification_model.pkl
```

## 4️⃣ Run the Web App

```bash
python app.py
```

Open the app in your browser:

```
http://127.0.0.1:5000/
```

---

# 🧪 How It Works

### 1. ML Model

* Uses TF-IDF vectorizer (1–2 ngrams)
* Multinomial Naive Bayes classifier
* Learns patterns from your dataset’s `Text` and `Language` columns

### 2. langdetect

Detects script-level language codes like:

* `kn` → Kannada
* `te` → Telugu
* `ta` → Tamil
* `hi` → Hindi
* `en` → English

### 3. Override Logic

If:

* ML says **Telugu**
* langdetect says **Kannada**

→ Final output becomes **Kannada**

This greatly improves accuracy for Indian languages with similar vocabulary or script patterns.

---

# 🖥️ Screenshots

(Add screenshots here if you want)

---

# 📈 Future Enhancements

Some ideas you can add later:

* Add support for more languages
* Add history of predictions
* Add “confidence score” display
* Deploy the app online (Render/Heroku/Vercel)
* Add API documentation page
* Add light/dark mode toggle

---

# 👨‍💻 Author

**@suhas sattigeri**

