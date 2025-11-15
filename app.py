from flask import Flask,request,render_template,redirect,url_for,flash
import requests
import os

app=Flask(__name__)
#app.secret_key = "your-secret-key" 
#app.secret_key = "a8f3b9c2e1d4g7h6k5j0l9m8n7b6v5c4"
#app.secret_key = os.environ.get("SECRET_KEY", "dev-key")

WTTR_BASE="https://wttr.in"
def fetch_weather(city:str):
    if not city:
        return None, "city is empty"
    url=f"{WTTR_BASE}/{city}"
    params={"format":"j1"}
    try:
        resp=requests.get(url,params=params,timeout=8)
        resp.raise_for_status()
    except requests.RequestException as e:
        return None,f"Network error:{e}"
    try:
        j=resp.json()
    except ValueError:
        return None,"Invalid response from weather server"
    try:
        cur=j["current_condition"][0]
        print(cur)  # To see what exact keys are present

       # description = cur.get("weatherDesc", [{"value": ""}])[0].get("value", "")
        #icon_url = choose_icon(description)
        weather={
            "temp_C":cur.get("temp_C"),
            "feels_like_C":cur.get("FeelsLikeC"),
            "humidity":cur.get("humidity"),
            "wind_kph":cur.get("windspeedKmph"),
            "description":cur.get("weatherDesc",[{"value":""}])[0].get("value",""),
            "weather.icon_url":cur.get("weatherIconUrl",[{"value":""}])[0].get("value",""),
            "raw":cur
                    }
        return weather,None
    except Exception as e:
        return None,f"Unexpected response structure:{e}"
@app.route("/",methods=["GET"])
def index():
    city=request.args.get("city","").strip()
    weather=None
    if city:
        w,err=fetch_weather(city)
        if err:
            flash(err)
        else:
            weather=w
    return render_template("index.html",weather=weather,city=city)
if __name__=="__main__":
    app.run(debug=True)
