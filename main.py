from flask import Flask, render_template

app = Flask(__name__)



@app.route('/password')
def password_page():
    password = 'hello'
    return render_template('password.html', password=password)




if __name__  == '__main__':
    app.run(debug=True)
