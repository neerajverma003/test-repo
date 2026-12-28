from flask import Flask, render_template
app = Flask(__name__)
#this is just for testing 

@app.route('/')
def hello_world():
    return render_template('index.html')
if mka


@app.route('/health')
def health():
    return 'Server is up and running'
