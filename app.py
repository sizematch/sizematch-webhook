from flask import Flask, request
app = Flask(__name__)
VERIFY_TOKEN = 'sizematch123'
@app.route('/api/webhook', methods=['GET', 'POST'])
def webhook():
    if request.method == 'GET':
        token = request.args.get('hub.verify_token')
        challenge = request.args.get('hub.challenge')
        if token == VERIFY_TOKEN:
            return challenge, 200
        return 'Invalid token'
    if request.method =='POST':
        print('New Message!', request.json)
        return 'ok', 200
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 500))
    app.run(host="0.0.0.0", port=port, debug=False)