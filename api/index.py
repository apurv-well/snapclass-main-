from http.server import BaseHTTPRequestHandler


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()

        html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SnapClass - AI Powered Attendance</title>
    <link rel="icon" href="https://i.ibb.co/YTYGn5qV/logo.png">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Inter', sans-serif;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
            color: #fff;
            padding: 2rem;
            overflow: hidden;
        }
        .bg-glow {
            position: fixed;
            width: 400px; height: 400px;
            border-radius: 50%;
            filter: blur(120px);
            opacity: 0.15;
            pointer-events: none;
            z-index: 0;
        }
        .glow-1 { top: -100px; left: -100px; background: #5865F2; }
        .glow-2 { bottom: -100px; right: -100px; background: #ff4b4b; }
        .container {
            position: relative;
            z-index: 1;
            max-width: 640px;
            text-align: center;
            animation: fadeInUp 0.8s ease-out;
        }
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(30px); }
            to   { opacity: 1; transform: translateY(0); }
        }
        .logo { width: 80px; margin-bottom: 1.5rem; border-radius: 20px; }
        h1 {
            font-size: 2.8rem;
            font-weight: 800;
            margin-bottom: 0.5rem;
            background: linear-gradient(90deg, #fff 0%, #a5b4fc 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .tagline {
            font-size: 1.15rem;
            color: rgba(255,255,255,0.7);
            margin-bottom: 2rem;
            line-height: 1.6;
        }
        .features {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1rem;
            margin-bottom: 2rem;
            text-align: left;
        }
        .feature {
            background: rgba(255,255,255,0.06);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 12px;
            padding: 1rem;
            backdrop-filter: blur(10px);
        }
        .feature-icon { font-size: 1.5rem; margin-bottom: 0.4rem; }
        .feature-title { font-weight: 600; font-size: 0.95rem; margin-bottom: 0.2rem; }
        .feature-desc { font-size: 0.8rem; color: rgba(255,255,255,0.55); }
        .btn-primary {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 1rem 2.5rem;
            background: #5865F2;
            color: #fff;
            border: none;
            border-radius: 12px;
            font-size: 1.1rem;
            font-weight: 600;
            cursor: pointer;
            text-decoration: none;
            transition: all 0.2s;
            box-shadow: 0 4px 24px rgba(88,101,242,0.35);
        }
        .btn-primary:hover {
            background: #4752C4;
            transform: translateY(-2px);
            box-shadow: 0 6px 32px rgba(88,101,242,0.45);
        }
        .note {
            margin-top: 2rem;
            padding: 1rem;
            border-radius: 10px;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.1);
            color: rgba(255,255,255,0.5);
            font-size: 0.85rem;
            line-height: 1.5;
        }
        @media (max-width: 500px) {
            h1 { font-size: 2rem; }
            .features { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="bg-glow glow-1"></div>
    <div class="bg-glow glow-2"></div>
    <div class="container">
        <img src="https://i.ibb.co/YTYGn5qV/logo.png" alt="SnapClass Logo" class="logo">
        <h1>SnapClass</h1>
        <p class="tagline">
            Making classroom attendance faster and smarter with AI-powered
            face recognition &amp; voice identification.
        </p>
        <div class="features">
            <div class="feature">
                <div class="feature-icon">📸</div>
                <div class="feature-title">Face Recognition</div>
                <div class="feature-desc">Snap a photo and instantly mark attendance for the entire class.</div>
            </div>
            <div class="feature">
                <div class="feature-icon">🎙️</div>
                <div class="feature-title">Voice Attendance</div>
                <div class="feature-desc">Identify students by their voice for hands-free roll call.</div>
            </div>
            <div class="feature">
                <div class="feature-icon">👩‍🏫</div>
                <div class="feature-title">Teacher Portal</div>
                <div class="feature-desc">Manage subjects, view records, and track attendance trends.</div>
            </div>
            <div class="feature">
                <div class="feature-icon">🎓</div>
                <div class="feature-title">Student Portal</div>
                <div class="feature-desc">Enroll via QR code, view your attendance, and manage courses.</div>
            </div>
        </div>
        <a href="https://snapclass-main.streamlit.app" class="btn-primary">
            🚀 Launch SnapClass App
        </a>
        <div class="note">
            SnapClass uses real-time AI features that require a full application server.
            The live app is hosted on Streamlit Community Cloud for the best experience.
        </div>
    </div>
</body>
</html>"""

        self.wfile.write(html.encode("utf-8"))
