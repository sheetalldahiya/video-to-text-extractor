document.addEventListener('DOMContentLoaded', () => {
    const videoInput = document.getElementById('videoInput');
    const processBtn = document.getElementById('processBtn');
    const fileNameSpan = document.getElementById('fileName');
    const statusDiv = document.getElementById('status');
    const transcriptionDiv = document.getElementById('transcription');
  
    videoInput.addEventListener('change', (e) => {
      if (e.target.files.length > 0) {
        fileNameSpan.textContent = e.target.files[0].name;
        processBtn.disabled = false;
        statusDiv.textContent = "";
        transcriptionDiv.textContent = "";
      } else {
        fileNameSpan.textContent = "No file chosen";
        processBtn.disabled = true;
      }
    });
  
    processBtn.addEventListener('click', async () => {
      if (!videoInput.files.length) return;
  
      const formData = new FormData();
      formData.append('video', videoInput.files[0]);
  
      statusDiv.textContent = "Processing video, please wait...";
      transcriptionDiv.textContent = "";
      processBtn.disabled = true;
  
      try {
        const response = await fetch('http://localhost:5000/upload', {
          method: 'POST',
          body: formData,
        });
  
        if (!response.ok) {
          throw new Error(`Server error: ${response.statusText} (${response.status})`);
        }
  
        const data = await response.json();
  
        if (data.error) {
          statusDiv.textContent = `Error: ${data.error}`;
        } else {
          statusDiv.textContent = `Completed in ${data.processing_time} seconds`;
          transcriptionDiv.textContent = data.transcription;
        }
      } catch (error) {
        statusDiv.textContent = `${error.message}`;
      } finally {
        processBtn.disabled = false;
      }
    });
  });
  