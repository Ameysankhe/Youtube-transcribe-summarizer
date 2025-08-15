# 🎥 YouTube Video Transcribe Summarizer

An easy-to-use Streamlit app that extracts transcripts from YouTube videos and generates **detailed, structured notes** using AI. Perfect for learners, researchers, and professionals who want to save time and get straight to the key points of a video.

---

## 🚀 Features

- **📥 YouTube Video Link Input** — Paste a YouTube video link directly into the app.  
- **📝 Transcript Extraction** — Automatically fetches the transcript for the provided video.  
- **📚 Detailed Notes Generation** — Uses AI to convert the transcript into clear, section-by-section notes.  
- **💻 Easy-to-Use Interface** — Built with Streamlit for a smooth, interactive user experience.  

---

## 🛠 Tech Stack

- **[Streamlit](https://streamlit.io/)** — Web app framework for Python.  
- **[YouTube Transcript API](https://pypi.org/project/youtube-transcript-api/)** — Fetches transcripts from YouTube videos.  
- **[Google Generative AI (Gemini)](https://ai.google.dev/)** — Generates structured notes from transcripts.  
- **Python 3.9+** — Core programming language.  

---

## 📦 Installation

1️⃣ **Clone the Repository**  
```bash
git clone https://github.com/Ameysankhe/Youtube-transcribe-summarizer.git
cd Youtube-transcribe-summarizer
```

2️⃣ **Create & Activate Virtual Environment**  
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

3️⃣ **Install Dependencies**  
```bash
pip install -r requirements.txt
```

4️⃣ **Set Up Environment Variables**  
Create a `.env` file in `config/` with your Gemini API key:  
```
GEMINI_API_KEY=your_api_key_here
```

---

## ▶️ Usage

Run the Streamlit app:  
```bash
streamlit run app.py
```

Steps inside the app:  
1. Paste your YouTube video link.  
2. View the video thumbnail for confirmation.  
3. Click **"Get Detailed Notes"**.  
4. Wait for the transcript extraction and AI-generated notes.  

---

## 📂 Project Structure

```
Youtube-transcribe-summarizer/
│
├── config/
│   └── .env               # Environment variables
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

## 📌 Example Output

**Detailed Notes** include:  
- Section-by-section summaries with timestamps.  
- Key terms and definitions.  
- A concise conclusion.  

