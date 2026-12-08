<div align="center">

# 🏠 Gurgaon Real Estate Analytics

**An end-to-end data science project: from web scraping to a deployed, interactive website for anyone looking for a house or flat in Gurgaon.**

[![Live App](https://img.shields.io/badge/Live%20App-Render-46E3B7?style=for-the-badge)](https://gurgaon-real-estate-project-1.onrender.com/)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Model-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)

[**Open the live app**](https://gurgaon-real-estate-project-1.onrender.com/) · [Report a problem](https://github.com/shravax/Gurgaon-Real-Estate-Project/issues)

</div>

> **Note:** the free hosting tier is slow to wake up, so the first load can take a while. The Price Predictor sometimes does not return a result on the free tier because the trained model file is over 100 MB (see [Limitations](#-limitations)).

---

## 📌 Overview

Buying a home in Gurgaon (Gurugram) is hard. Prices differ widely between sectors, listings are scattered across portals, and it is difficult to tell whether an asking price is fair. This project solves that with one website where a user can:

- 📊 **Explore the market**: price levels and distributions by sector, property type and BHK
- 💰 **Estimate a price** for a property from its details
- 🏢 **Find apartments**: projects near a landmark, and projects similar to one they like

Every stage was built by me: data collection, cleaning, EDA, feature engineering, modelling, the recommender system, the Streamlit app and deployment.

---

## ✨ Features

| Page | What you can do |
|---|---|
| **Home** | Project overview and headline stats (listings, sectors, average price, average price per sqft) |
| **Price Predictor** | Enter 12 property details and get an estimated price range in crore |
| **Analysis App** | Sector price maps, amenity word cloud, area vs price, BHK distribution, house vs flat comparison, top and bottom sectors, sector-by-BHK heatmap, correlation heatmap |
| **Recommend Apartments** | Find apartments within a radius of a landmark, and get the most similar apartments to a chosen project |

---

## 🧭 Repository Guide

This repository uses **two branches**. Each has a different purpose.

### `main` — research, data and documents
Everything behind the project: the data, the analysis and the write-ups.

| Content | Description |
|---|---|
| **CSV files** | Every data stage, from raw scraped data to the final model-ready dataset |
| **Jupyter notebooks** | Preprocessing, imputation, outlier treatment, feature engineering and selection, EDA, visualization, model selection and the recommender system |
| **Gurgaon GeoJSON** | Sector boundaries used for the map visuals |
| **Documentation** | Full technical documentation (math, geometric intuition, UML) |
| **Report** | The complete project report |
| **Diagrams** | Architecture and UML diagrams |

### `master` — the deployed web app
Everything needed to run the application.

```
master/
├── Home.py                         # Home page (entry point)
├── pages/
│   ├── 1_Price Predictor.py        # Price prediction page
│   ├── 2_Analysis App.py           # Market analysis page
│   └── 3_Recommend Apartments.py   # Recommender page
├── datasets/                       # CSVs, GeoJSON and pickle files used by the app
│   └── *.pkl                       # trained pipeline and similarity matrices
└── requirements.txt
```

---

## 🧱 How It Works

```mermaid
flowchart LR
    A[Scrape flats and houses] --> B[Merge and clean]
    B --> C[Impute and treat outliers]
    C --> D[Feature engineering]
    D --> E[Feature selection]
    E --> F[Model selection and tuning]
    F --> G[(pipeline.pkl)]
    H[Scrape apartment projects] --> I[Recommender system]
    I --> J[(similarity pickles)]
    G --> K[Streamlit app]
    J --> K
```

### 1. Data collection and cleaning
- Listings were scraped from **99acres.com**: **3,017 flats** and **1,044 houses**, merged into **3,961** records.
- Cleaning included unit conversion (sq. m. and sq. yd. to sq. ft.), price normalisation to crore, and grouping property age into five categories.
- **Missing values** were filled with rule-based and mode-based imputation. For example, built-up area was derived as `super built-up / 1.105` or `carpet / 0.9`.
- **Outliers** were flagged with the IQR rule and inspected. Genuine expensive properties were kept and clear data errors were removed.
- Final model data: **3,554 properties across 104 sectors** (2,804 flats and 750 houses).

### 2. Feature engineering and selection
- **Furnishing type** from K-Means clustering (k = 3) on furnishing details
- **Luxury score** from a weighted sum of amenities, binned into Low, Medium and High
- **Floor category** (Low, Mid, High) from the floor number
- Seven selection methods compared: correlation, Random Forest, Gradient Boosting and permutation importance, LASSO, RFE and SHAP
- `price_per_sqft` was dropped to prevent **target leakage**

### 3. Price prediction model
- The target is **log-transformed**: `z = ln(1 + price)`, and predictions are converted back with `exp(z) - 1`.
- Preprocessing: standardisation for numeric features, ordinal and one-hot encoding for categories, and **target encoding** for the 104 sectors.
- Several models were compared with **10-fold cross-validation**. Tree ensembles (Random Forest, Extra Trees, XGBoost) were clearly ahead of the linear models.
- Final model: **Random Forest (500 trees)**.

| Metric | Result (cross-validated) |
|---|---|
| R² | about **0.90** |
| MAE | about **0.46 crore** |

The app shows an indicative range of the prediction ± 0.22 crore.

### 4. Recommender system
Scores **247 apartment projects** by combining three signals with cosine similarity:

| Signal | Weight |
|---|---|
| Facilities (TF-IDF) | 30 |
| Price, area and BHK | 20 |
| Location (landmark proximity) | 8 |

---

## 🛠️ Tech Stack

| Purpose | Tools |
|---|---|
| Data collection | Web scraping (99acres.com) |
| Analysis and modelling | Jupyter Notebook, Microsoft Excel, pandas, NumPy, scikit-learn, XGBoost, category_encoders, SHAP |
| Visualization | Matplotlib, Seaborn, Plotly, WordCloud |
| Web app | Streamlit (built in PyCharm), custom font SF Pro Display |
| Persistence | Pickle files |
| Deployment | Render (free tier) |
| Version control | Git, GitHub, Git LFS |

---

## 🚀 Run Locally

The app lives on the **`master`** branch.

```bash
# 1. Clone the repository and switch to the app branch
git clone https://github.com/shravax/Gurgaon-Real-Estate-Project.git
cd Gurgaon-Real-Estate-Project
git checkout master

# 2. Download the large model file (stored with Git LFS)
git lfs install
git lfs pull

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the app
streamlit run Home.py
```

> Install [Git LFS](https://git-lfs.com/) first. Without it, `pipeline.pkl` is downloaded as a tiny pointer file and the Price Predictor will not work.

To explore the data and notebooks instead, check out the `main` branch.

---

## ⚠️ Limitations

- **Free hosting:** the service sleeps when idle (slow first load) and has limited memory.
- **Price Predictor reliability:** the trained pipeline is over 100 MB, so on the free tier it sometimes fails to return a result.
- **Fixed price band:** the ±0.22 crore range is a heuristic, and the cross-validated error is about 0.46 crore, so the band can understate the true uncertainty.
- **Static data:** listings come from a one-time scrape and are not updated automatically.
- **Scope:** Gurgaon only, and only flats and houses.

## 🔮 Future Work

- Shrink and cache the model so the predictor is reliable on free hosting
- Replace the fixed band with real prediction intervals (quantile regression or conformal prediction)
- Refresh data automatically with scheduled scraping
- Show recommendations on a map and extend to more cities
- Move to a paid host for faster inference

---

## 📚 Documentation

Full documentation, the project report and diagrams are in the **`main`** branch. They cover the data pipeline, mathematical formulation, geometric intuition, UML design, deployment and results in detail.

---

## 👤 Author

**Shravan Aldar**
T.Y. B.Sc. Data Science and AI, JSPM University, Pune

- GitHub: [@shravax](https://github.com/shravax)

---

> **Disclaimer:** Prices are model estimates based on scraped listing data. They are indicative only and are not an official valuation or financial advice.
