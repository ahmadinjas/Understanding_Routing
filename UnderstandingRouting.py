
from flask import Flask
app = Flask(__name__)



@app.route('/')
def hello_world():
    return 'Hello World!'



@app.route('/Champion')
def champion():
    return 'Champion'


@app.route('/say/<name>')
def hi(name):
    print(name)
    return 'Hi '+ name


@app.route('/repeat/<int:id>/<name>')
def repeat(id , name):
    print(id)
    print(name)
    return (name + "<br>") * id 


@app.route('/<path:unknown>')

def cateh_all(unknown):
    return "Sorry! No response . Try again."



if __name__=='__main__': 
    app.run(debug=True)