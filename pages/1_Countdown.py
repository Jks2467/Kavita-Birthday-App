import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime
from pathlib import Path
import base64

st.set_page_config(
    page_title="For Someone Special ❤️",
    page_icon="❤️",
    layout="wide"
)

# =========================================================
# CONFIGURATION
# =========================================================

# Change this to the actual birthday
birthday = datetime(2026, 12, 9, 0, 0, 0)

image_folder = Path("assets/slideshow")

# =========================================================
# LOAD SLIDESHOW IMAGES
# =========================================================

images = (
    list(image_folder.glob("*.jpg"))
    + list(image_folder.glob("*.jpeg"))
    + list(image_folder.glob("*.png"))
    + list(image_folder.glob("*.JPG"))
)

image_data = []

for img in images:

    extension = img.suffix.lower()

    if extension in [".jpg", ".jpeg"]:
        mime = "image/jpeg"
    else:
        mime = "image/png"

    encoded = base64.b64encode(img.read_bytes()).decode()

    image_data.append(
        f"data:{mime};base64,{encoded}"
    )

# =========================================================
# HTML / CSS / JAVASCRIPT
# =========================================================

birthday_string = birthday.strftime("%Y-%m-%dT%H:%M:%S")

images_js = str(image_data)

html_code = f"""
<!DOCTYPE html>

<html>

<head>

<style>

* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    font-family: Georgia, serif;
    color: white;
    overflow: hidden;
}}

.background {{
    position: relative;
    height: 680px;
    width: 100%;
    border-radius: 25px;
    overflow: hidden;

    background:
        linear-gradient(
            120deg,
            rgba(25, 5, 30, 0.85),
            rgba(90, 15, 70, 0.55),
            rgba(10, 10, 35, 0.85)
        );

    animation: gradientMove 8s ease infinite alternate;
}}

@keyframes gradientMove {{
    0% {{ background-position: 0% 50%; }}
    100% {{ background-position: 100% 50%; }}
}}

.slideshow {{
    position: absolute;
    inset: 0;
    z-index: 0;
}}

.slideshow img {{
    position: absolute;
    width: 100%;
    height: 100%;
    object-fit: cover;

    opacity: 0;
    transition: opacity 2s ease-in-out;

    filter: brightness(0.35);
}}

.slideshow img.active {{
    opacity: 1;
}}

.overlay {{
    position: absolute;
    inset: 0;
    z-index: 1;

    background:
        linear-gradient(
            to bottom,
            rgba(15, 5, 20, 0.35),
            rgba(15, 5, 20, 0.75)
        );
}}

.content {{
    position: relative;
    z-index: 2;

    height: 100%;
    display: flex;
    flex-direction: column;

    justify-content: center;
    align-items: center;

    text-align: center;
    padding: 25px;
}}

.subtitle {{
    font-size: 18px;
    letter-spacing: 5px;
    text-transform: uppercase;
    color: #ffd6e7;
}}

h1 {{
    font-size: 48px;
    margin: 20px 0;
    color: #ffffff;

    text-shadow:
        0 0 10px #ff4f9a,
        0 0 30px #ff4f9a;
}}

.message {{
    font-size: 20px;
    font-style: italic;
    color: #ffe4ef;
    margin-bottom: 35px;
}}

.countdown {{
    display: flex;
    justify-content: center;
    gap: 15px;
    flex-wrap: wrap;
}}

.time-box {{
    width: 125px;
    padding: 20px 10px;

    border-radius: 18px;

    background: rgba(255,255,255,0.12);
    backdrop-filter: blur(12px);

    border: 1px solid rgba(255,255,255,0.25);

    box-shadow:
        0 0 20px rgba(255, 105, 180, 0.15);

    animation: pulse 2s infinite ease-in-out;
}}

@keyframes pulse {{
    0%, 100% {{
        transform: translateY(0);
        box-shadow: 0 0 10px rgba(255,105,180,0.15);
    }}

    50% {{
        transform: translateY(-5px);
        box-shadow: 0 0 25px rgba(255,105,180,0.4);
    }}
}}

.number {{
    display: block;
    font-size: 42px;
    font-weight: bold;
    color: #ffffff;
}}

.label {{
    display: block;
    margin-top: 8px;

    font-size: 13px;
    letter-spacing: 3px;
    color: #ffd6e7;
    text-transform: uppercase;
}}

.footer {{
    margin-top: 35px;
    font-size: 18px;
    color: #ffd6e7;
}}

.heart {{
    position: absolute;
    bottom: -40px;
    color: #ff8fbd;
    opacity: 0.5;
    font-size: 25px;

    animation: floatUp 10s linear infinite;
}}

@keyframes floatUp {{
    0% {{
        transform: translateY(0) rotate(0deg);
        opacity: 0;
    }}

    10% {{
        opacity: 0.6;
    }}

    100% {{
        transform: translateY(-750px) rotate(360deg);
        opacity: 0;
    }}
}}

@media (max-width: 600px) {{

    .background {{
        height: 720px;
    }}

    h1 {{
        font-size: 34px;
    }}

    .subtitle {{
        font-size: 12px;
        letter-spacing: 3px;
    }}

    .message {{
        font-size: 17px;
    }}

    .time-box {{
        width: 105px;
        padding: 15px 5px;
    }}

    .number {{
        font-size: 32px;
    }}

}}

</style>

</head>

<body>

<div class="background">

    <div class="slideshow" id="slideshow"></div>

    <div class="overlay"></div>

    <div id="hearts"></div>

    <div class="content">

        <div class="subtitle">
            A little countdown to a beautiful day
        </div>

        <h1>Something Special Awaits ❤️</h1>

        <div class="message">
            Some days are special.
            Some people make every day special.
        </div>

        <div class="countdown">

            <div class="time-box">
                <span class="number" id="days">00</span>
                <span class="label">Days</span>
            </div>

            <div class="time-box">
                <span class="number" id="hours">00</span>
                <span class="label">Hours</span>
            </div>

            <div class="time-box">
                <span class="number" id="minutes">00</span>
                <span class="label">Minutes</span>
            </div>

            <div class="time-box">
                <span class="number" id="seconds">00</span>
                <span class="label">Seconds</span>
            </div>

        </div>

        <div class="footer">
            Until your special day ✨
        </div>

    </div>

</div>

<script>

const birthday = new Date("{birthday_string}").getTime();

const images = {images_js};

const slideshow = document.getElementById("slideshow");

let currentImage = 0;

// --------------------------------------------------
// SLIDESHOW
// --------------------------------------------------

if (images.length > 0) {{

    images.forEach((src, index) => {{

        const img = document.createElement("img");

        img.src = src;

        if (index === 0) {{
            img.classList.add("active");
        }}

        slideshow.appendChild(img);

    }});

    const slides = slideshow.querySelectorAll("img");

    setInterval(() => {{

        slides[currentImage].classList.remove("active");

        currentImage = (currentImage + 1) % slides.length;

        slides[currentImage].classList.add("active");

    }}, 2000);

}}

// --------------------------------------------------
// COUNTDOWN
// --------------------------------------------------

function updateCountdown() {{

    const now = new Date().getTime();

    const difference = birthday - now;

    if (difference <= 0) {{

        document.getElementById("days").innerText = "00";
        document.getElementById("hours").innerText = "00";
        document.getElementById("minutes").innerText = "00";
        document.getElementById("seconds").innerText = "00";

        document.querySelector("h1").innerText =
            "The Special Day Is Here ❤️";

        document.querySelector(".footer").innerText =
            "Happy Birthday 🎂";

        return;

    }}

    const days = Math.floor(difference / (1000 * 60 * 60 * 24));

    const hours = Math.floor(
        (difference / (1000 * 60 * 60)) % 24
    );

    const minutes = Math.floor(
        (difference / (1000 * 60)) % 60
    );

    const seconds = Math.floor(
        (difference / 1000) % 60
    );

    document.getElementById("days").innerText =
        String(days).padStart(2, "0");

    document.getElementById("hours").innerText =
        String(hours).padStart(2, "0");

    document.getElementById("minutes").innerText =
        String(minutes).padStart(2, "0");

    document.getElementById("seconds").innerText =
        String(seconds).padStart(2, "0");

}}

updateCountdown();

setInterval(updateCountdown, 1000);

// --------------------------------------------------
// FLOATING HEARTS
// --------------------------------------------------

const hearts = document.getElementById("hearts");

for (let i = 0; i < 20; i++) {{

    const heart = document.createElement("div");

    heart.className = "heart";
    heart.innerHTML = "❤️";

    heart.style.left = Math.random() * 100 + "%";
    heart.style.animationDuration = (6 + Math.random() * 8) + "s";
    heart.style.animationDelay = Math.random() * 10 + "s";
    heart.style.fontSize = (15 + Math.random() * 25) + "px";

    hearts.appendChild(heart);

}}

</script>

</body>

</html>
"""

# =========================================================
# RENDER ANIMATION
# =========================================================

components.html(
    html_code,
    height=700,
    scrolling=False
)

# =========================================================
# NAVIGATION TO PAGE 2
# =========================================================

st.markdown("---")

st.page_link(
    "pages/2_Birthday.py",
    label="🎁 Open Your Birthday Surprise",
    icon="🎂"
)
