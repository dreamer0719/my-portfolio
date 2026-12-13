from flask import Flask, render_template

# This creates your Flask application
app = Flask(__name__)

# The @app.route decorator tells Flask which URL should trigger this function.
# '/' means the home page.
@app.route('/')
def home():
    # render_template looks inside the "templates" folder for your HTML file
    return render_template('index.html')

# This tells the server to run when you execute the script
if __name__ == '__main__':
    # debug=True means the server will automatically update if you change your code
    app.run(debug=True)