import streamlit as st
import pandas as pd

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="AI Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# ----------------------------
# Load Dataset
# ----------------------------
movies = pd.read_csv("movies.csv")

# ----------------------------
# Custom CSS
# ----------------------------
st.markdown("""
<style>

.stApp{
    background-color:#141414;
    color:white;
}

.main-title{
    text-align:center;
    color:#E50914;
    font-size:48px;
    font-weight:bold;
}

.sub-title{
    text-align:center;
    color:#BBBBBB;
    font-size:20px;
}

.movie-card{
    background:#1F1F1F;
    padding:20px;
    border-radius:15px;
    border-left:6px solid #E50914;
    margin-bottom:15px;
}

.rating{
    color:gold;
    font-weight:bold;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# Title
# ----------------------------

st.markdown("<div class='main-title'>🎬 AI Movie Recommendation System</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Find the perfect movie based on your interests.</div>", unsafe_allow_html=True)

st.write("")

# ----------------------------
# Sidebar
# ----------------------------

st.sidebar.header("🎯 Your Preferences")

genre = st.sidebar.selectbox(
    "Genre",
    sorted(movies["Genre"].unique())
)

language = st.sidebar.selectbox(
    "Language",
    sorted(movies["Language"].unique())
)

rating = st.sidebar.slider(
    "Minimum Rating",
    1,
    10,
    8
)

sort = st.sidebar.selectbox(
    "Sort By",
    ["Highest Rating","Latest Year"]
)

recommend = st.sidebar.button("🎬 Recommend")

# ----------------------------
# Recommendation Logic
# ----------------------------

if recommend:

    result = movies[
        (movies["Genre"] == genre) &
        (movies["Language"] == language) &
        (movies["Rating"] >= rating)
    ]

    if sort == "Highest Rating":
        result = result.sort_values("Rating", ascending=False)
    else:
        result = result.sort_values("Year", ascending=False)

    st.success(f"{len(result)} Movie(s) Recommended")

    if len(result) > 0:

        cols = st.columns(2)

        for i, (_, row) in enumerate(result.iterrows()):

            with cols[i % 2]:

                st.markdown(f"""
<div class="movie-card">

# 🎥 {row['Title']}

**🎭 Genre:** {row['Genre']}

**🌍 Language:** {row['Language']}

**📅 Year:** {row['Year']}

<div class="rating">
⭐ {row['Rating']}/10
</div>

</div>
""", unsafe_allow_html=True)

    else:

        st.error("No recommendations found.")

else:

    st.info("Choose your preferences from the sidebar and click Recommend.")

# ----------------------------
# Dataset Preview
# ----------------------------

with st.expander("📂 View Dataset"):
    st.dataframe(movies, use_container_width=True)

st.divider()

st.caption("Developed using Python • Pandas • Streamlit")