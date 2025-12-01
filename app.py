from flask import Flask, render_template, request, jsonify


app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    try:
        a = float(data.get('a', 0))
        b = float(data.get('b', 0))
        op = data.get('op')
        if op == '+':
            res = a + b
        elif op == '-':
            res = a - b
        elif op == '*':
            res = a * b
        elif op == '/':
            res = a / b if b != 0 else 'Error: divide by zero'
        else:
            res = 'Error: unknown op'
        return jsonify({'result': res})
    except Exception as e:
        return jsonify({'result': f'Error: {e}'})


if __name__ == '__main__':
    app.run(debug=True)