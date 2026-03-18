# Pandas Fundamentals Reference – Movie Review Dataset

## Overview

This repository is a **personal learning and reference guide** for core pandas functionality.

It was created to build a solid understanding of how to work with tabular data in Python using pandas, and to serve as a **go-to reference** for common operations.

This is **not intended to be a full production project**, but rather a structured walkthrough of key pandas concepts using a real dataset.

---

## Purpose

The goal of this project is to practice and demonstrate:

- Loading and inspecting datasets
- Understanding DataFrames
- Selecting and filtering data
- Creating new columns
- Performing basic statistical analysis
- Grouping and aggregating data
- Working with text data

It acts as a **practical cheat sheet** for revisiting pandas fundamentals.

---

## Dataset

The dataset used is a movie review sentiment dataset containing:

- `text` → the movie review
- `label` → sentiment classification
  - `0` = negative review
  - `1` = positive review

You can download the dataset from Kaggle here:

https://www.kaggle.com/datasets/columbine/imdb-dataset-sentiment-analysis-in-csv-format?resource=download

### Setup Instructions

1. Download the dataset from the link above  
2. Extract the ZIP file  
3. Place `Train.csv` in the root of the project directory:

```
movie-data-analyzer
│
├── movie_analysis.py
├── Train.csv
├── README.md
└── .gitignore
```

---

## Requirements

To run this project, you will need:

- Python 3.x
- pandas

---

## Installation

Install pandas using pip:

```
pip install pandas
```

---

## Running the Script

Run the script from the project directory:

```
python movie_analysis.py
```

---

## What the Script Does

The script walks through key pandas concepts step-by-step:

---

### 1. Load Dataset

Loads the CSV file into a pandas DataFrame:

```
df = pd.read_csv("Train.csv")
```

---

### 2. Inspect the Data

Displays:

- first few rows (`head`)
- dataset shape
- column names
- data types

---

### 3. Select Data

Access specific columns such as:

```
df["text"]
df["label"]
```

---

### 4. Filter Data

Filter rows using conditions:

```
df[df["label"] == 1]
df[(df["label"] == 0) & (df["text"].str.len() < 50)]
```

---

### 5. Count Data

Count occurrences using:

```
len(...)
```

---

### 6. Create New Columns

Add a new column:

```
df["review_length"] = df["text"].str.len()
```

---

### 7. Perform Basic Statistics

Calculate:

- mean
- max
- min

---

### 8. Sort Data

Sort reviews by length:

```
df.sort_values("review_length", ascending=False)
```

---

### 9. Group Data

Group by sentiment label:

```
df.groupby("label")["review_length"].mean()
```

---

### 10. Sample Data

Retrieve random rows:

```
df.sample(5)
```

---

### 11. String Operations

Work with text data:

- length calculation
- keyword search
- case transformations

---

## Key Concepts Demonstrated

This project covers core pandas concepts:

- DataFrame structure
- Column selection
- Boolean filtering
- Vectorized operations
- Grouping and aggregation
- String manipulation

---

## Notes

- This repository is intended as a **learning resource and reference**, not a polished data science project.
- The focus is on **understanding pandas fundamentals**, not building a full application.
- The dataset is sourced from Kaggle and may be updated or modified independently.

---

## Future Improvements

Possible extensions include:

- Adding visualizations using matplotlib
- Performing deeper sentiment analysis
- Cleaning and preprocessing text data
- Expanding into machine learning

---

## Summary

This project demonstrates the foundational workflow of working with data in pandas:

```
Load data
→ Inspect data
→ Filter and transform
→ Analyze
→ Extract insights
```

These skills form the basis of:

- data analysis
- data science
- machine learning