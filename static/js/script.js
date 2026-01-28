document.addEventListener("DOMContentLoaded", () => {
  console.log("AI Vision Pro initialized");

  // Smooth appearance of the container
  const container = document.querySelector(".container");
  container.style.opacity = "0";
  setTimeout(() => {
    container.style.transition = "opacity 1s ease-in-out";
    container.style.opacity = "1";
  }, 100);

  const videoFeed = document.getElementById("video-feed");
  const statusText = document.getElementById("status-text");

  videoFeed.addEventListener("error", () => {
    statusText.textContent = "Camera disconnected or error";
    statusText.parentElement.querySelector(".dot").style.background = "#ef4444";
    statusText.parentElement.querySelector(".dot").style.boxShadow =
      "0 0 10px #ef4444";
    statusText.parentElement.querySelector(".dot").style.animation = "none";
  });

    const captureBtn = document.getElementById('capture-btn');
    const resultDiv = document.getElementById('capture-result');
    const lastImg = document.getElementById('last-capture');
    const downloadLink = document.getElementById('download-link');

    captureBtn.addEventListener('click', async () => {
        captureBtn.disabled = true;
        captureBtn.innerText = 'Capturing...';
        
        try {
            const response = await fetch('/capture');
            const data = await response.json();
            
            if (data.status === 'success') {
                lastImg.src = data.url;
                downloadLink.href = data.url;
                resultDiv.style.display = 'block';
                resultDiv.scrollIntoView({ behavior: 'smooth' });
            } else {
                alert('Error: ' + data.message);
            }
        } catch (error) {
            alert('Failed to connect to server');
        } finally {
            captureBtn.disabled = false;
            captureBtn.innerText = 'Capture Photo';
        }
    });
});
