from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        # Placeholder for sending email: print to console
        print(f"Name: {name}, Email: {email}, Message: {message}")
        return "Thank you for your message!"
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)