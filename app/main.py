import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)

# The Ambassador's address is hardcoded to localhost on a specific port.
# The app doesn't know or care where the real service is.
AMBASSADOR_URL = os.environ.get("AMBASSADOR_URL", "http://localhost:8080")

@app.route("/")
def make_request():
  try:
    print(f"App is making a request to its ambassador at: {AMBASSADOR_URL}")
    response = requests.get(AMBASSADOR_URL)
    response.raise_for_status() # Raise an exception if the response status is 4xx or 5xx

    # We return the content from the external service, proxied through the ambassador.
    return f"""
      <h2>Request sent via Ambassador</h2>
      <p>Ambassador responded with status code: {response.status_code}</p>
      <hr>
      <h3>Content from External Service:</h3>
      <div>{response.text}</div>
    """, 200

  except requests.exceptions.RequestException as e:
    print(f"Error connecting to ambassador: {e}")
    return jsonify({"error": "Could not connect to the external service via ambassador.", "details": str(e)}), 503

if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5001)

