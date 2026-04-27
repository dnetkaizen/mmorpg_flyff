from flask import Flask, request, jsonify
from flask_cors import CORS
from analyzer import analyze_frame

app = Flask(__name__)
CORS(app)  # allow requests from Chrome extension


@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Receives a base64 screenshot of the target panel from the extension.
    Returns mob name, danger type, and whether it's safe to attack.

    Body: { "screenshot": "<base64 PNG>" }
    Response: {
        "name": "Young Lawolf",
        "type": "normal" | "aggressive" | "dangerous",
        "safe": true | false,
        "confidence": 0.95
    }
    """
    data = request.get_json()
    if not data or 'screenshot' not in data:
        return jsonify({'error': 'missing screenshot'}), 400

    try:
        result = analyze_frame(data['screenshot'])
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
