from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder='.')

def process_svdhjasvjha():
    s = "svdhjasvjha"
    # Example operation: reverse the string
    return s[::-1]

@app.route('/')
def index():
    return send_from_directory('', 'index.html')

@app.route('/api/reverse')
def api_reverse():
    result = process_svdhjasvjha()
    return jsonify({"result": result})

if __name__ == '__main__':
    app.run(debug=True)