"""Start Waitress and open the browser only after binding the local port."""

import os
import webbrowser

from waitress import create_server

from app import create_app

app = create_app()
port = int(os.getenv("PORT", "5000"))
server = create_server(app, host="127.0.0.1", port=port, threads=6)
url = f"http://127.0.0.1:{server.effective_port}/"
print(f"Open {url} and keep this window open. Press Ctrl+C to stop.", flush=True)
webbrowser.open(url)
server.run()
