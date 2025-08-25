from flask import Flask, request, jsonify
from flask_cors import CORS
import subprocess
import speech_recognition as sr
import tempfile
import os
import time

app = Flask(__name__)
CORS(app)  # Enable CORS

# Configure these paths according to your system
FFMPEG_PATH = r"E:\Users\Documents\ffmpeg-2025-03-31-git-35c091f4b7-full_build\bin\ffmpeg.exe"

@app.route('/upload', methods=['POST'])
def handle_upload():
    if 'video' not in request.files:
        return jsonify({'error': 'No video file uploaded'}), 400
    
    video_file = request.files['video']
    
    try:
        # Create temporary directory for processing
        with tempfile.TemporaryDirectory() as tmpdir:
            # Save uploaded video
            video_path = os.path.join(tmpdir, "uploaded_video.mp4")
            video_file.save(video_path)
            
            # Generate temporary output paths
            mp3_path = os.path.join(tmpdir, "audio.mp3")
            wav_path = os.path.join(tmpdir, "audio.wav")
            
            # Convert video to audio
            subprocess.run(
                [FFMPEG_PATH, "-y", "-i", video_path, mp3_path],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            
            # Convert to WAV format
            subprocess.run(
                [FFMPEG_PATH, "-y", "-i", mp3_path, "-ac", "1", "-ar", "16000", wav_path],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            
            # Transcribe audio
            recognizer = sr.Recognizer()
            with sr.AudioFile(wav_path) as source:
                audio = recognizer.record(source)
            
            start_time = time.time()
            text = recognizer.recognize_google(audio)
            processing_time = round(time.time() - start_time, 2)
            
            return jsonify({
                'transcription': text,
                'processing_time': processing_time
            })
    
    except subprocess.CalledProcessError as e:
        return jsonify({'error': f"FFmpeg processing failed: {str(e)}"}), 500
    except sr.UnknownValueError:
        return jsonify({'error': "Could not understand audio"}), 400
    except Exception as e:
        return jsonify({'error': f"Server error: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)

