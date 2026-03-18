import pandas as pd


# Helper function for clean section headers
def section(title):
    print("\n" + "=" * 50)
    print(f"{title}")
    print("=" * 50 + "\n")


# =====================================================
# STEP 1 — Load Dataset
# =====================================================

section("STEP 1 — LOAD DATASET")

df = pd.read_csv("Train.csv")
print("Dataset loaded successfully.\n")

# =====================================================
# STEP 2 — Initial Inspection
# =====================================================

section("STEP 2 — INITIAL INSPECTION")

print("First 5 rows:\n")
print(df.head())

print("\nDataset shape (rows, columns):")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nData info:")
df.info()

# =====================================================
# STEP 3 — Selecting Data
# =====================================================

section("STEP 3 — SELECTING DATA")

print("Text column (first 5 rows):\n")
print(df["text"].head())

print("\nLabel column (first 5 rows):\n")
print(df["label"].head())

# =====================================================
# STEP 4 — Filtering
# =====================================================

section("STEP 4 — FILTERING")

# Positive reviews
positive_reviews = df[df["label"] == 1]
print("Positive reviews (sample):\n")
print(positive_reviews.head())

# Negative reviews
negative_reviews = df[df["label"] == 0]
print("\nNegative reviews (sample):\n")
print(negative_reviews.head())

# Short negative reviews
negative_reviews_short = df[
    (df["label"] == 0) & (df["text"].str.len() < 50)
    ]

print("\nShort negative reviews (< 50 chars):\n")
print(negative_reviews_short.head())

# =====================================================
# STEP 5 — Counting
# =====================================================

section("STEP 5 — COUNTING")

num_positive = len(positive_reviews)
num_negative = len(negative_reviews)

print(f"Total positive reviews: {num_positive}")
print(f"Total negative reviews: {num_negative}")

# =====================================================
# STEP 6 — Creating New Columns
# =====================================================

section("STEP 6 — CREATING NEW COLUMN")

df["review_length"] = df["text"].str.len()

print("Preview with new 'review_length' column:\n")
print(df[["text", "review_length"]].head())

# =====================================================
# STEP 7 — Basic Statistics
# =====================================================

section("STEP 7 — BASIC STATISTICS")

print(f"Average review length: {df['review_length'].mean()}")
print(f"Longest review length: {df['review_length'].max()}")
print(f"Shortest review length: {df['review_length'].min()}")

# =====================================================
# STEP 8 — Sorting
# =====================================================

section("STEP 8 — SORTING")

sorted_df = df.sort_values("review_length", ascending=False)

print("Top 5 longest reviews:\n")
print(sorted_df.head())

print("\nTop 5 shortest reviews:\n")
print(sorted_df.tail())

# =====================================================
# STEP 9 — Grouping
# =====================================================

section("STEP 9 — GROUPING")

grouped = df.groupby("label")["review_length"].mean()

print("Average review length by label:")
print(grouped)

# =====================================================
# STEP 10 — Sampling
# =====================================================

section("STEP 10 — SAMPLING")

print("1 random review:\n")
print(df.sample(1))

print("\n5 random reviews:\n")
print(df.sample(5))

# =====================================================
# STEP 11 — String Operations
# =====================================================

section("STEP 11 — STRING OPERATIONS")

print("Text lengths (first 5):\n")
print(df["text"].str.len().head())

# Keyword search
keyword = "Batman"
query_results = df[df["text"].str.contains(keyword, case=False)]

print(f"\nReviews containing '{keyword}' (sample):\n")
print(query_results.head())

print(f"\nTotal matches: {len(query_results)}")

# Case transformations
print("\nOriginal text (sample):\n")
print(df["text"].head())

print("\nLowercase version:\n")
print(df["text"].head().str.lower())

print("\nUppercase version:\n")
print(df["text"].head().str.upper())
