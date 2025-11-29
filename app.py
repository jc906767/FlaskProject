from flask import Flask

app = Flask(__name__)


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit and return a float."""
    return celsius * 9.0 / 5 + 32


@app.route('/')
def hello_world():
    return '<h1>Hello World :)</h1>'


@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"Hello {name}"


# New route for temperature conversion
@app.route('/f/<celsius>')
def convert_c_to_f(celsius):
    """Convert Celsius from the URL and display Fahrenheit with helpful text."""
    try:
        celsius_value = float(celsius)
        fahrenheit_value = celsius_to_fahrenheit(celsius_value)
        #Version 2: show input and output value
        return f"{celsius_value}°C = {fahrenheit_value:.2f}°F"
    except ValueError:
        return "Invalid Celsius value. Please enter a number."



if __name__ == '__main__':
    app.run()
