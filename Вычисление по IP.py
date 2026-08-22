import requests

def get_location():
    # Получаем данные о местоположении по IP
    response = requests.get('https://ipinfo.io/')
    data = response.json()
    
    # Выводим информацию о местоположении
    print(data)
    city = data['city']
    region = data['region']
    country = data['country']
    location = f"{city}, {region}, {country}"
    print("Приблизительное местоположение:", location)
    print(data['loc'], 'Посмотри на гугл картах')
    
    # Создаем ссылку на Google Карты
    city_query = city.replace(" ", "+")
    map_link = f"https://www.google.com/maps/place/{city_query}"
    print("Ссылка на Google Карты города:", map_link)

get_location()