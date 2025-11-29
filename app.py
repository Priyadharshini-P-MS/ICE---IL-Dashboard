
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Witness Archive Dashboard", layout="wide")

st.title("📚 Witness Archive: ICE Raid Narratives in Chicago")

@st.cache_data
def load_data():
    df = pd.read_csv("Data set urls.csv")
    df = df.dropna(subset=['url', 'title'])
    df['url_link'] = df['url'].apply(lambda x: f'<a href="{x}" target="_blank">Read Article</a>')
    return df

df = load_data()

with st.sidebar:
    st.header("🔎 Filters")
    emotion_filter = st.multiselect("Emotion", sorted(df["emotion"].unique()), default=sorted(df["emotion"].unique()))
    theme_filter = st.multiselect("Theme", sorted(df["theme"].dropna().unique()), default=sorted(df["theme"].dropna().unique()))
    source_filter = st.multiselect("Source", sorted(df["source"].dropna().unique()))

filtered_df = df[df["emotion"].isin(emotion_filter) & df["theme"].isin(theme_filter)]
if source_filter:
    filtered_df = filtered_df[filtered_df["source"].isin(source_filter)]

st.markdown("### Emotion Distribution")
st.bar_chart(filtered_df["emotion"].value_counts())

st.markdown("### Theme Distribution")
st.bar_chart(filtered_df["theme"].value_counts())

st.markdown("### Narrative Viewer\nFiltered narratives below (title shown, link in description):")
styled_df = filtered_df[["title", "url_link", "emotion", "theme", "source"]].rename(
    columns={"title": "Title", "url_link": "Description", "emotion": "Emotion", "theme": "Theme", "source": "Source"}
)
st.write(styled_df.to_html(escape=False, index=False), unsafe_allow_html=True)
