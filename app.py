import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Config
st.set_page_config(page_title="Movie Rating Analysis", layout="wide")

# Title
st.title("🎬 Movie Rating Analysis Dashboard")

# Load Dataset
df = pd.read_csv("IMDB-Movie-Data.csv")

# Dataset Preview
st.header("Dataset Preview")
st.dataframe(df.head())

# Dataset Info
st.header("Dataset Statistics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Movies", len(df))

with col2:
    st.metric("Average Rating", round(df["Rating"].mean(), 2))

with col3:
    st.metric("Highest Rating", df["Rating"].max())

# Rating Distribution
st.header("Rating Distribution")

fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(df["Rating"], bins=20)
ax.set_title("Distribution of Movie Ratings")
ax.set_xlabel("Rating")
ax.set_ylabel("Number of Movies")

st.pyplot(fig)

# Top Rated Movies
st.header("Top 10 Rated Movies")

top_movies = df.nlargest(10, "Rating")[["Title", "Rating"]]

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(top_movies["Title"], top_movies["Rating"])
ax.set_title("Top 10 Rated Movies")
plt.xticks(rotation=45)

st.pyplot(fig)

# Movies Per Year
st.header("Movies Released Per Year")

movies_per_year = df["Year"].value_counts().sort_index()

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(
    movies_per_year.index,
    movies_per_year.values,
    marker="o"
)

ax.set_title("Movies Released Per Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Movies")

st.pyplot(fig)

# Revenue vs Rating
st.header("Revenue vs Rating")

fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(
    df["Rating"],
    df["Revenue (Millions)"]
)

ax.set_xlabel("Rating")
ax.set_ylabel("Revenue (Millions)")
ax.set_title("Revenue vs Rating")

st.pyplot(fig)

# Top Directors
st.header("Top Directors")

top_directors = df["Director"].value_counts().head(10)

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(
    top_directors.index,
    top_directors.values
)

ax.set_title("Top Directors by Number of Movies")
plt.xticks(rotation=45)

st.pyplot(fig)

# Conclusion
st.header("Conclusion")

st.write("""
### Key Insights

- Most movies have ratings between 6 and 8.
- Average movie rating is around 6.72.
- Higher rated movies generally receive more votes.
- The dataset contains movies released between 2006 and 2016.
- Revenue and Metascore columns contain some missing values.
- A few directors have contributed multiple movies in the dataset.
""")