from flask import Flask, render_template_string
import requests
import xml.etree.ElementTree as ET

app = Flask(__name__)

@app.route('/')
def live_scores():
    # RSS feed URL from Cricinfo
    rss_url = "https://static.cricinfo.com/rss/livescores.xml"

    try:
        # Fetch the RSS feed data
        response = requests.get(rss_url)
        response.raise_for_status()  # Check for errors
        response.encoding = 'utf-8'

        # Parse XML content
        root = ET.fromstring(response.text)

        # Extract match titles and links
        matches = []
        for item in root.findall(".//item"):
            title = item.find("title").text
            link = item.find("link").text
            matches.append({"title": title, "link": link})

    except Exception as e:
        matches = []
        print("Error fetching RSS feed:", e)

    # Simple HTML template
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>🏏 Live Cricket Scores</title>
        <meta http-equiv="refresh" content="60"> <!-- Refresh every 60 seconds -->
        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #f0f0f0;
                text-align: center;
                padding: 30px;
            }
            h1 {
                color: #006400;
            }
            .match {
                background-color: white;
                padding: 15px;
                margin: 10px auto;
                width: 60%;
                border-radius: 10px;
                box-shadow: 0 2px 5px rgba(0,0,0,0.2);
                transition: transform 0.2s;
            }
            .match:hover {
                transform: scale(1.03);
            }
            a {
                color: #1a73e8;
                text-decoration: none;
                font-weight: bold;
            }
            a:hover {
                color: #0b5394;
            }
            .footer {
                margin-top: 20px;
                font-size: 14px;
                color: #555;
            }
        </style>
    </head>
    <body>
        <h1>🏏 Live Cricket Scores</h1>
        {% if matches %}
            {% for match in matches %}
                <div class="match">
                    <p>{{ match.title }}</p>
                    <a href="{{ match.link }}" target="_blank">View Details</a>
                </div>
            {% endfor %}
        {% else %}
            <p>No live matches available right now.</p>
        {% endif %}
        <div class="footer">Page refreshes every 60 seconds ⏱️</div>
    </body>
    </html>
    '''
    return render_template_string(html, matches=matches)

if __name__ == "__main__":
    app.run(debug=True)

