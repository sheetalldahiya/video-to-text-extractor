# Video to Text Extractor  

A web application that extracts speech from videos and converts it into text using **Flask**, **FFmpeg**, and **Google Speech Recognition**.  

## Features  
- Upload video files through a clean, modern UI  
- Extracts audio from video using **FFmpeg**  
- Converts audio to text using **SpeechRecognition (Google Web Speech API)**  
- Displays transcription in real-time on the frontend  
- Handles errors gracefully (unsupported files, unclear audio, etc.)  

---

## Tech Stack  
**Frontend**:  
- HTML5, CSS3, JavaScript  

**Backend**:  
- Python (Flask)  
- Flask-CORS  

**Audio Processing**:  
- FFmpeg (for extracting audio)  
- SpeechRecognition library (Google API)  
