from flask import Flask, render_template_string, request
import random

app = Flask(__name__)

pranks = [
    "😂 You just got April Fooled!",
    "🤡 That was a trap!",
    "😜 You really believed this was normal?",
    "🎭 Surprise! It's a prank!",
    "🤣 Better luck next time!"
]

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Ultimate April Fool 🎭</title>
    <style>
        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #667eea, #764ba2);
            height: 100vh;
            margin: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            overflow: hidden;
            color: white;
        }
        .card {
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            padding: 40px;
            border-radius: 25px;
            text-align: center;
            box-shadow: 0 20px 40px rgba(0,0,0,0.3);
            max-width: 420px;
        }
        input {
            padding: 10px;
            width: 80%;
            border-radius: 10px;
            border: none;
            margin-bottom: 15px;
        }
        button {
            padding: 12px 25px;
            border: none;
            border-radius: 12px;
            background: #ff4b5c;
            color: white;
            font-size: 16px;
            cursor: pointer;
        }
        #message {
            margin-top: 20px;
            font-size: 20px;
            display: none;
        }
        .overlay {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            display: none;
            justify-content: center;
            align-items: center;
            flex-direction: column;
            z-index: 10;
        }
        #hack {
            background: black;
            color: red;
            font-size: 28px;
        }
        #cam {
            background: black;
            color: lime;
            font-size: 24px;
        }
        .camera-box {
            width: 200px;
            height: 150px;
            border: 3px solid lime;
            margin-top: 20px;
            position: relative;
        }
        .scan-line {
            width: 100%;
            height: 2px;
            background: lime;
            position: absolute;
            animation: scan 2s infinite;
        }
        @keyframes scan {
            0% { top: 0; }
            100% { top: 100%; }
        }
    </style>
</head>
<body>

<div class="overlay" id="hack">⚠️ SYSTEM HACKED ⚠️<br>Accessing device...</div>

<div class="overlay" id="cam">
    📷 Camera Access Granted...<br>
    Scanning Face...
    <div class="camera-box">
        <div class="scan-line"></div>
    </div>
</div>

<div class="card">
    <h1>🎁 Special Card</h1>
    <p>Enter your name 👇</p>
    <input type="text" id="name" placeholder="Your name">
    <br>
    <button onclick="startPrank()">Open Card</button>
    <div id="message"></div>
</div>

<audio id="beep">
    <source src="https://www.soundjay.com/button/beep-07.mp3" type="audio/mpeg">
</audio>

<script>
function startPrank() {
    let name = document.getElementById('name').value || "Friend";
    let hack = document.getElementById('hack');
    let cam = document.getElementById('cam');

    hack.style.display = 'flex';
    document.getElementById('beep').play();

    setTimeout(() => {
        hack.innerHTML = "💀 Uploading your secrets...";
    }, 1500);

    setTimeout(() => {
        hack.style.display = 'none';
        cam.style.display = 'flex';
    }, 3000);

    setTimeout(() => {
        cam.innerHTML = "📡 Sending data to server...";
    }, 5000);

    setTimeout(() => {
        cam.style.display = 'none';
        fetch('/get?name=' + name)
        .then(res => res.text())
        .then(data => {
            let msg = document.getElementById('message');
            msg.style.display = 'block';
            msg.innerHTML = data + "<br><br><div style='font-size:80px;'>🎁😆🎉</div>";
        });
    }, 7000);
}
</script>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(html)

@app.route('/get')
def get():
    name = request.args.get('name', 'Friend')
    prank = random.choice(pranks)
    return f"🎉 Hey {name}! 🎉<br><br>{prank}<br><br>😆 Relax… nothing was hacked or recorded!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)