from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>College Event Management System</h1>
    <p>Welcome to our college event portal!</p>
    """

if __name__ == '__main__':
    app.run(debug=True)
