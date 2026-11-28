import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime
from pathlib import Path
import base64

st.set_page_config(
    page_title="Your Birthday Surprise ❤️",
    page_icon="🎂",
    layout="wide"
)

# =====================================================
# CONFIGURATION
# =====================================================

# IMPORTANT: Set the actual birthday here
birthday = datetime(2026, 12, 9, 0, 0, 0)

birthday_image_path = Path("assets/birthday.JPG")

birthday_image = ""

if birthday_image_path.exists():
    birthday_image = base64.b64encode(
        birthday_image_path.read_bytes()
    ).decode()

# Convert birthday to JS-readable local date/time
birthday_js = birthday.strftime("%Y-%m-%dT%H:%M:%S")

# =====================================================
# HTML
# =====================================================

html_code = f"""
<!DOCTYPE html>

<html>

<head>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>

* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    font-family: Georgia, serif;
    color: white;
}}

.scene {{
    position: relative;
    width: 100%;
    height: 850px;
    overflow: hidden;
    border-radius: 25px;

    background:
        radial-gradient(circle at top, #51245f, #170b25 65%, #080611);
}}

.stars {{
    position: absolute;
    inset: 0;
    background-image:
        radial-gradient(white 1px, transparent 1px),
        radial-gradient(#ffc6e3 1px, transparent 1px);

    background-size: 80px 80px, 130px 130px;
    background-position: 0 0, 40px 60px;

    opacity: 0.35;
    animation: starMove 25s linear infinite;
}}

@keyframes starMove {{
    from {{ background-position: 0 0, 40px 60px; }}
    to {{ background-position: 0 500px, 40px 560px; }}
}}

.ambient-glow {{
    position: absolute;
    width: 500px;
    height: 500px;
    background: #ff4fa3;
    border-radius: 50%;
    filter: blur(140px);
    opacity: 0.20;
    left: 50%;
    top: 40%;
    transform: translate(-50%, -50%);
    animation: glow 5s ease-in-out infinite alternate;
}}

@keyframes glow {{
    from {{ opacity: 0.10; transform: translate(-50%, -50%) scale(0.8); }}
    to {{ opacity: 0.30; transform: translate(-50%, -50%) scale(1.2); }}
}}

.content {{
    position: relative;
    z-index: 3;
    width: 100%;
    height: 100%;

    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;

    padding: 25px;
    text-align: center;
}}

.small-title {{
    color: #ffcae4;
    font-size: 14px;
    letter-spacing: 5px;
    text-transform: uppercase;
}}

.main-title {{
    font-size: 48px;
    color: #fff;

    text-shadow:
        0 0 15px #ff69b4,
        0 0 35px #ff1493;

    margin: 20px 0;
}}

.message {{
    max-width: 700px;
    font-size: 19px;
    line-height: 1.8;
    color: #ffe4f1;
}}

.hidden {{
    display: none !important;
}}

#lockScreen,
#birthdayScreen {{
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
}}

#lockScreen {{
    animation: fadeIn 1.5s ease;
}}

#birthdayScreen {{
    animation: fadeIn 2s ease;
}}

@keyframes fadeIn {{
    from {{ opacity: 0; }}
    to {{ opacity: 1; }}
}}

/* ===================================================
   LOCK SCREEN
=================================================== */

.lock-icon {{
    font-size: 60px;
    animation: lockFloat 3s ease-in-out infinite;
}}

@keyframes lockFloat {{
    0%, 100% {{ transform: translateY(0); }}
    50% {{ transform: translateY(-12px); }}
}}

.gift {{
    position: relative;
    width: 150px;
    height: 140px;
    margin: 35px auto 25px;

    animation: giftFloat 3s ease-in-out infinite;

    filter: drop-shadow(0 0 25px rgba(255, 105, 180, 0.5));
}}

@keyframes giftFloat {{
    0%, 100% {{ transform: translateY(0) rotate(-2deg); }}
    50% {{ transform: translateY(-15px) rotate(2deg); }}
}}

.gift-box {{
    position: absolute;
    bottom: 0;
    width: 150px;
    height: 100px;
    background: linear-gradient(135deg, #ff69b4, #c2185b);
    border-radius: 10px;
}}

.gift-lid {{
    position: absolute;
    top: 20px;
    left: -8px;
    width: 166px;
    height: 30px;
    border-radius: 8px;

    background: linear-gradient(135deg, #ffb6d9, #ff4f9a);
}}

.gift-ribbon {{
    position: absolute;
    left: 65px;
    top: 20px;
    bottom: 0;
    width: 22px;
    background: #ffe27a;
}}

.gift-ribbon-horizontal {{
    position: absolute;
    left: 0;
    right: 0;
    top: 60px;
    height: 20px;
    background: #ffe27a;
}}

.gift-bow {{
    position: absolute;
    top: -8px;
    left: 48px;
    width: 55px;
    height: 30px;
}}

.gift-bow:before,
.gift-bow:after {{
    content: "";
    position: absolute;
    width: 32px;
    height: 24px;

    border: 8px solid #ffe27a;
    border-radius: 50%;
}}

.gift-bow:before {{
    left: -8px;
    transform: rotate(-30deg);
}}

.gift-bow:after {{
    right: -8px;
    transform: rotate(30deg);
}}

.lock-message {{
    margin-top: 20px;
    color: #ffd7e9;
    font-size: 18px;
}}

.timer {{
    display: flex;
    gap: 12px;
    justify-content: center;
    flex-wrap: wrap;
    margin-top: 30px;
}}

.timer-card {{
    min-width: 95px;
    padding: 15px;

    border: 1px solid rgba(255,255,255,0.2);
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(10px);

    border-radius: 15px;

    animation: cardPulse 2s infinite ease-in-out;
}}

@keyframes cardPulse {{
    0%, 100% {{ box-shadow: 0 0 5px #ff69b4; }}
    50% {{ box-shadow: 0 0 18px #ff69b4; }}
}}

.timer-number {{
    font-size: 30px;
    font-weight: bold;
}}

.timer-label {{
    font-size: 11px;
    letter-spacing: 2px;
    color: #ffc5df;
    margin-top: 5px;
}}

.lock-footer {{
    margin-top: 35px;
    color: #ffb9d9;
    font-size: 17px;
    animation: blink 2.5s infinite;
}}

@keyframes blink {{
    0%, 100% {{ opacity: 1; }}
    50% {{ opacity: 0.5; }}
}}

/* ===================================================
   BIRTHDAY SCREEN
=================================================== */

#birthdayScreen {{
    background:
        radial-gradient(circle at center, rgba(255, 105, 180, 0.2), transparent 65%);
}}

.celebration-title {{
    font-size: 50px;
    line-height: 1.2;

    animation: titleGlow 2s ease-in-out infinite alternate;
}}

@keyframes titleGlow {{
    from {{
        text-shadow: 0 0 10px #ff69b4;
    }}

    to {{
        text-shadow:
            0 0 25px #ff69b4,
            0 0 45px #ff1493;
    }}
}}

.balloons {{
    position: absolute;
    inset: 0;
    pointer-events: none;
    overflow: hidden;
}}

.balloon {{
    position: absolute;
    bottom: -150px;

    width: 65px;
    height: 85px;

    border-radius: 50% 50% 45% 45%;

    animation: balloonRise linear infinite;
    opacity: 0.85;
}}

.balloon:after {{
    content: "";
    position: absolute;

    width: 1px;
    height: 100px;

    background: rgba(255,255,255,0.4);

    top: 82px;
    left: 50%;
}}

@keyframes balloonRise {{
    from {{
        transform: translateY(0);
    }}

    to {{
        transform: translateY(-1100px);
    }}
}}

.cake {{
    position: relative;
    margin-top: 35px;
    width: 220px;
    height: 220px;
}}

.cake-bottom {{
    position: absolute;
    bottom: 10px;
    left: 20px;
    width: 180px;
    height: 80px;

    background: linear-gradient(135deg, #ffb6c1, #ff69b4);
    border-radius: 15px 15px 25px 25px;

    box-shadow: 0 0 30px rgba(255,105,180,0.4);
}}

.cake-top {{
    position: absolute;
    bottom: 90px;
    left: 20px;
    width: 180px;
    height: 45px;

    background: #fff0f5;
    border-radius: 50%;
}}

.cake-drip {{
    position: absolute;
    bottom: 65px;
    left: 30px;
    width: 160px;
    height: 35px;

    background: #fff0f5;
    border-radius: 0 0 15px 15px;
}}

.candle {{
    position: absolute;
    bottom: 125px;
    width: 13px;
    height: 45px;

    background: repeating-linear-gradient(
        45deg,
        #fff,
        #fff 5px,
        #ff69b4 5px,
        #ff69b4 10px
    );

    border-radius: 3px;
}}

.candle:nth-child(1) {{
    left: 70px;
}}

.candle:nth-child(2) {{
    left: 105px;
}}

.candle:nth-child(3) {{
    left: 140px;
}}

.flame {{
    position: absolute;
    top: -25px;
    left: -4px;

    width: 20px;
    height: 25px;

    background: radial-gradient(circle, #fff, #ffcc00, #ff6600);

    border-radius: 50% 50% 50% 0;

    transform: rotate(-45deg);

    filter: drop-shadow(0 0 12px orange);

    animation: flicker 0.3s infinite alternate;
}}

@keyframes flicker {{
    from {{ transform: rotate(-45deg) scale(0.9); }}
    to {{ transform: rotate(-45deg) scale(1.1); }}
}}

.flames-off .flame {{
    display: none;
}}

.candle-button {{
    margin-top: 15px;
    padding: 14px 25px;

    color: white;
    font-size: 16px;
    font-family: Georgia, serif;

    border: 1px solid #ffb6d9;
    border-radius: 30px;

    background: linear-gradient(135deg, #ff69b4, #9b287b);

    cursor: pointer;

    box-shadow: 0 0 20px rgba(255,105,180,0.3);

    transition: 0.3s;
}}

.candle-button:hover {{
    transform: scale(1.05);
    box-shadow: 0 0 30px rgba(255,105,180,0.6);
}}

.birthday-photo {{
    max-width: 280px;
    max-height: 220px;
    object-fit: cover;
    border-radius: 20px;
    margin-top: 20px;

    border: 2px solid rgba(255,255,255,0.4);

    box-shadow: 0 0 30px rgba(255,105,180,0.3);
}}

.wish-message {{
    max-width: 650px;
    font-size: 20px;
    line-height: 1.8;
    color: #ffe4f1;
    margin-top: 20px;
}}

.confetti {{
    position: absolute;
    top: -20px;

    width: 10px;
    height: 15px;

    animation: confettiFall linear infinite;
}}

@keyframes confettiFall {{
    from {{
        transform: translateY(-20px) rotate(0deg);
    }}

    to {{
        transform: translateY(900px) rotate(720deg);
    }}
}}

@media(max-width:600px) {{

    .scene {{
        height: 850px;
    }}

    .main-title {{
        font-size: 32px;
    }}

    .celebration-title {{
        font-size: 36px;
    }}

    .message {{
        font-size: 16px;
    }}

    .timer-card {{
        min-width: 75px;
        padding: 12px 8px;
    }}

    .timer-number {{
        font-size: 24px;
    }}

    .cake {{
        transform: scale(0.85);
        margin-top: 10px;
    }}

    .wish-message {{
        font-size: 17px;
    }}

}}

</style>

</head>

<body>

<div class="scene">

    <div class="stars"></div>

    <div class="ambient-glow"></div>

    <!-- =========================================
         BEFORE BIRTHDAY
    ========================================== -->

    <div id="lockScreen">

        <div class="content">

            <div class="small-title">
                A little secret awaits
            </div>

            <h1 class="main-title">
                Not Yet... ❤️
            </h1>

            <div class="lock-icon">
                🔒
            </div>

            <div class="gift">

                <div class="gift-box"></div>

                <div class="gift-lid"></div>

                <div class="gift-ribbon"></div>

                <div class="gift-ribbon-horizontal"></div>

                <div class="gift-bow"></div>

            </div>

            <div class="message">
                There's something waiting inside this little gift.
                <br>
                But some surprises are worth waiting for...
            </div>

            <div class="lock-message">
                Your special day is getting closer ✨
            </div>

            <div class="timer">

                <div class="timer-card">
                    <div class="timer-number" id="days">00</div>
                    <div class="timer-label">Days</div>
                </div>

                <div class="timer-card">
                    <div class="timer-number" id="hours">00</div>
                    <div class="timer-label">Hours</div>
                </div>

                <div class="timer-card">
                    <div class="timer-number" id="minutes">00</div>
                    <div class="timer-label">Minutes</div>
                </div>

                <div class="timer-card">
                    <div class="timer-number" id="seconds">00</div>
                    <div class="timer-label">Seconds</div>
                </div>

            </div>

            <div class="lock-footer">
                ❤️ Made with love. Open on your birthday. ❤️
            </div>

        </div>

    </div>

    <!-- =========================================
         BIRTHDAY SCREEN
    ========================================== -->

    <div id="birthdayScreen" class="hidden">

        <div class="balloons" id="balloons"></div>

        <div class="content">

            <div class="small-title">
                Today is all about you
            </div>

            <h1 class="celebration-title">
                HAPPY BIRTHDAY! 🎉
            </h1>

            <div class="message">
                Today, the world became a little more beautiful
                because you were born.
            </div>

            <!-- Birthday Photo -->

            {f'<img class="birthday-photo" src="data:image/jpeg;base64,{birthday_image}">' if birthday_image else ''}

            <!-- Cake -->

            <div class="cake" id="cake">

                <div class="cake-bottom"></div>

                <div class="cake-top"></div>

                <div class="cake-drip"></div>

                <div class="candle">
                    <div class="flame"></div>
                </div>

                <div class="candle">
                    <div class="flame"></div>
                </div>

                <div class="candle">
                    <div class="flame"></div>
                </div>

            </div>

            <button class="candle-button" id="blowButton" onclick="blowCandles()">
                🌬️ Blow Out The Candles
            </button>

            <div class="wish-message" id="wishMessage">
                May every dream you carry in your heart find its way to you.
                May your days be filled with laughter, love, peace,
                and countless reasons to smile.
                <br><br>
                Make a wish... ❤️
            </div>

        </div>

    </div>

    <div id="confetti"></div>

</div>

<script>

// =====================================================
// BIRTHDAY CONFIGURATION
// =====================================================

const birthday = new Date("{birthday_js}").getTime();

const lockScreen = document.getElementById("lockScreen");
const birthdayScreen = document.getElementById("birthdayScreen");

// =====================================================
// COUNTDOWN
// =====================================================

function updateCountdown() {{

    const now = new Date().getTime();

    const difference = birthday - now;

    // Birthday has arrived
    if (difference <= 0) {{

        lockScreen.classList.add("hidden");
        birthdayScreen.classList.remove("hidden");

        launchBalloons();
        launchConfetti();

        return;

    }}

    // Birthday has not arrived yet
    lockScreen.classList.remove("hidden");
    birthdayScreen.classList.add("hidden");

    const days = Math.floor(
        difference / (1000 * 60 * 60 * 24)
    );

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

// =====================================================
// BALLOONS
// =====================================================

let balloonsStarted = false;

function launchBalloons() {{

    if (balloonsStarted) return;

    balloonsStarted = true;

    const balloonContainer = document.getElementById("balloons");

    const balloonColors = [
        "#ff69b4",
        "#ffc0cb",
        "#9370db",
        "#ffd700",
        "#ff8c00",
        "#87ceeb"
    ];

    for (let i = 0; i < 18; i++) {{

        const balloon = document.createElement("div");

        balloon.className = "balloon";

        balloon.style.left = Math.random() * 100 + "%";

        balloon.style.background =
            balloonColors[Math.floor(Math.random() * balloonColors.length)];

        balloon.style.animationDuration =
            (8 + Math.random() * 10) + "s";

        balloon.style.animationDelay =
            (Math.random() * 8) + "s";

        balloonContainer.appendChild(balloon);

    }}

}}

// =====================================================
// CONFETTI
// =====================================================

let confettiStarted = false;

function launchConfetti() {{

    if (confettiStarted) return;

    confettiStarted = true;

    const confettiContainer = document.getElementById("confetti");

    const colors = [
        "#ff69b4",
        "#ffd700",
        "#ffffff",
        "#9370db",
        "#00ffff",
        "#ff4500"
    ];

    for (let i = 0; i < 100; i++) {{

        const piece = document.createElement("div");

        piece.className = "confetti";

        piece.style.left = Math.random() * 100 + "%";

        piece.style.background =
            colors[Math.floor(Math.random() * colors.length)];

        piece.style.animationDuration =
            (3 + Math.random() * 6) + "s";

        piece.style.animationDelay =
            Math.random() * 5 + "s";

        confettiContainer.appendChild(piece);

    }}

}}

// =====================================================
// BLOW CANDLES
// =====================================================

function blowCandles() {{

    const cake = document.getElementById("cake");

    const button = document.getElementById("blowButton");

    const message = document.getElementById("wishMessage");

    cake.classList.add("flames-off");

    button.innerText = "✨ Candles Blown!";

    message.innerHTML = `
        <h2>✨ Your wish is on its way! ✨</h2>
        May this year bring you everything
        your heart has been wishing for.
        <br><br>
        ❤️ Happy Birthday ❤️
    `;

    launchConfetti();

}}

</script>

</body>

</html>
"""

# =====================================================
# RENDER
# =====================================================

components.html(
    html_code,
    height=870,
    scrolling=False
)
