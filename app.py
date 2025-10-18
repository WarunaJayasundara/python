from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/page1')
def page_one():
    return render_template('page1.html')

@app.route('/page2')
def page_two():
    return render_template('page2.html')

if __name__ == '__main__':
    
    app.run(debug=True)
