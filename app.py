from flask import Flask

# Create the application instance
app = Flask(__name__)

# Define a "route" (the URL path)
@app.route('/')
def home():
    return "<h1>Hello! This is my first Flask app.</h1>"

# Run the app
if __name__ == "__main__":
    app.run(debug=True)