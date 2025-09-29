from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        text = request.form.get('search-textbox', '').strip()
        if text:
            return redirect(url_for('search_page', text=text))
        else:
            return '', 204
    return render_template('index.html')

@app.route('/search/<text>')
def search_page(text):
    return render_template('search-page.html', text=text)

@app.route('/<param>')
def go_to(param):
    return render_template(f'{param}.html')
@app.route('/trending')
def trending():
    return render_template("trending.html")
@app.route('/classics')
def classics():
    return render_template("classics.html")

@app.route('/lunch')
def lunch():
    return render_template("lunch.html")

@app.route('/desserts')
def desserts():
    return render_template("desserts.html")


if __name__ == '__main__':
    app.run(debug=True)
