import requests
from flask import Flask, render_template
app = Flask(__name__)
def get_site_weather():
    #Manila Coordinates
    LAT = "14.60"
    LONG = "120.98"
    URL = f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LONG}&current_weather=true"

    try:
        response = requests.get(URL)
        data= response.json()
        return data['current_weather']
    except:
        return None #Handle Errors Gracefully

def check_safety(weather_data):
    #Default status
    status= {
        "crane_lift": "SAFE",
        "concrete_pour": "SAFE",
        "color": "green"
    }
    wind_speed= weather_data['windspeed']
    temperature= weather_data['temperature']

    if wind_speed > 30:
        status['crane_lift']= "STOP WORK! (High Wind)"
        status['color']= "red"

    if temperature > 35:
        status['concrete_pour']= "CAUTION! (Add Retarder)"
        if status['color'] != 'red':
            status['color']= 'orange'
    return status

@app.route('/')
def home ():
    weather= get_site_weather()
    safety_report= check_safety(weather)

    return render_template('dashboard.html', weather=weather, safety=safety_report)

if __name__ == '__main__':
    app.run(debug=True)
