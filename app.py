import os 
import time
from dotenv import load_dotenv
import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi
import google.generativeai as genai

load_dotenv(dotenv_path='config/.env')

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

ytt_api = YouTubeTranscriptApi()

def extract_transcript_details(youtube_video_url):
    try: 
        video_id=youtube_video_url.split("=")[1]
        transcript_snippets=ytt_api.fetch(video_id)

        transcript = " ".join(snippet.text for snippet in transcript_snippets)

        return transcript.strip()
        
    except Exception as e:
        raise e
    

prompt = """You are an expert note-taker and summarizer of YouTube video transcripts.

Your task:
- Analyze the provided transcript.
- Identify the key topics discussed.
- Generate detailed, well-organized notes in the exact format below.

Rules:
- Output ONLY the notes in the format specified.
- Do NOT include any preamble, explanation, or phrases like "Sure, here are your notes".
- Do NOT repeat or rephrase the instructions.
- Start your output directly with the first section heading.

Format:

### Section-by-Section Summary
- **[Insert first major topic/timestamp here]**: Provide a concise summary of this section in 2-3 sentences.
- **[Insert second major topic/timestamp here]**: Provide a concise summary of this section in 2-3 sentences.
(Continue for all major sections)

### Key Terms & their Definitions
- **[Term 1]**: One-sentence definition.
- **[Term 2]**: One-sentence definition.

### Conclusion
- 2-3 sentence overall summary.

Here is the transcript you need to summarize: """

def generate_gemini_content(transcript_text, prompt):
    model=genai.GenerativeModel("gemini-2.5-pro")
    response=model.generate_content(prompt+transcript_text)
    return response.text

st.title("Youtube Transcrpt to Detailed Notes Converter")
youtube_link = st.text_input("Enter Youtube Video Link:")

if youtube_link:
    video_id = youtube_link.split("=")[-1]
    st.image(f"http://img.youtube.com/vi/{video_id}/0.jpg", use_container_width=True)

if st.button("Get Detailed Notes"):
    transcript_text = extract_transcript_details(youtube_link)

    if transcript_text:
        success_placeholder = st.empty()
        success_placeholder.success("Transcript extracted successfully!")

        time.sleep(2)

        success_placeholder.empty()

        with st.spinner("Generating detailed notes..."):
            summary = generate_gemini_content(transcript_text, prompt)

        st.markdown("Detailed Notes:")
        st.write(summary)