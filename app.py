from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = 'bae59f833b0b94b498bb6692120e52bd'  # Your OpenWeatherMap API key

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None
    if request.method == 'POST':
        city = request.form['city']
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url).json()
        
        if response.get('cod') == 200:
            weather_data = {
                'city': response['name'],
                'country': response['sys']['country'],
                'temperature': response['main']['temp'],
                'description': response['weather'][0]['description'],
                'humidity': response['main']['humidity'],
                'wind_speed': response['wind']['speed'],
                'main': response['weather'][0]['main']  # Added for dynamic background
            }
        else:
            weather_data = {'error': 'City not found'}

    return render_template('index.html', weather=weather_data)

if __name__ == '__main__':
    app.run(debug=True)

