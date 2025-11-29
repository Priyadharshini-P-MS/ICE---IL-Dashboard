# Witness Archive Dashboard: ICE Raids in Chicago

This Streamlit dashboard visualizes public testimonies and emotional themes from news articles related to ICE raids in Chicago.

## 📊 Features
- Interactive donut and bar charts of emotions and themes
- Filter by emotion, theme, or news source
- Clickable article links and titles
- View narratives segmented by emotion or topic

## 📁 Dataset
The included `Data set urls.csv` contains:
- Title
- URL (clickable)
- Emotion
- Theme
- Source
- Date

## 🚀 Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🌐 Deploying to Render or Streamlit Cloud
- Push your files to a public GitHub repo
- Create a new **Web Service** in [Render](https://render.com/)
- Set start command: `streamlit run app.py`
- Ensure `requirements.txt` is included for dependency installation

## 📝 License
This project is for research and public interest. Data is collected from public sources with attribution.

## 🤝 Acknowledgments
Special thanks to community outlets documenting immigration enforcement in Chicago.
