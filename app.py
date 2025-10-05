# This is a simple magic website
from flask import Flask
app = Flask(__name__)

# This is the home page spell
@app.route('/')
def hello_world():
    return '<h1>Hello, DevOps Wizard!</h1><p>My Magic Blog is Working!</p>'

# This spell makes the website run
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)