from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    # Fetching database status from environment variable
    db_host = os.environ.get('DB_HOST', 'Database Not Connected')
    
    # Modern Glassmorphic HTML & CSS UI
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Kubernetes Cloud Cluster App</title>
        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            }}
            body {{
                background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
                height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                overflow: hidden;
                color: #fff;
            }}
            .container {{
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(12px);
                -webkit-backdrop-filter: blur(12px);
                border: 1px solid rgba(255, 255, 255, 0.1);
                border-radius: 20px;
                padding: 40px;
                width: 90%;
                max-width: 500px;
                text-align: center;
                box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
                animation: fadeIn 1s ease-in-out;
            }}
            h1 {{
                font-size: 2.2rem;
                margin-bottom: 15px;
                background: linear-gradient(to right, #38bdf8, #818cf8);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }}
            p {{
                color: #94a3b8;
                font-size: 1.1rem;
                margin-bottom: 25px;
            }}
            .status-badge {{
                display: inline-block;
                background: rgba(16, 185, 129, 0.2);
                border: 1px solid #10b981;
                color: #34d399;
                padding: 10px 20px;
                border-radius: 30px;
                font-weight: 600;
                font-size: 0.95rem;
                box-shadow: 0 0 15px rgba(16, 185, 129, 0.3);
            }}
            @keyframes fadeIn {{
                from {{ opacity: 0; transform: translateY(20px); }}
                to {{ opacity: 1; transform: translateY(0); }}
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Cluster App Live! 🚀</h1>
            <p>Your multi-service network architecture is successfully orchestrated via Kubernetes.</p>
            <div class="status-badge">
                🔗 DB Connected to: {db_host}
            </div>
        </div>
    </body>
    </html>
    """
    return html_content

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)