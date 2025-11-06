from django.shortcuts import render

# Create your views here.
import requests
from django.shortcuts import render

def weather_view(request):
    weather_data=None
    error=None
    if request.method=="POST":
        city=request.POST.get('city')
        api_key="8e3a43f2e7b93b4111a7d598820b2107"
        url=f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response=requests.get(url)
        if response.status_code==200:
            data=response.json()
            weather_data={
                'city':city,
                'temperature':data["main"]["temp"],
                'description':data['weather'][0]['description'].title(),
                'icon':data['weather'][0]['icon'],


            }
        else:
            error="City not found.Please try again "
    return render(request,'weather/weather.html',{
        'weather_data':weather_data,
        'error':error
    })
