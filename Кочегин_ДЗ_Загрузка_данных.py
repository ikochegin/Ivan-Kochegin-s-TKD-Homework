import json

from plotly.graph_objs import Layout
from plotly import offline

filename = 'eq_data_30_day_m1.json' #Загрузка данных

with open(filename) as f:
    all_eq_data = json.load(f)

#16.7. Получение заголовка из метаданных для автоматизации
map_title = all_eq_data['metadata']['title']

#Получение списка землетрясений
all_eq_dicts = all_eq_data['features']

mags, lons, lats, hover_texts = [], [], [], [] #списки для хранения данных

#16.6. Рефакторинг (без временных переменных)
for eq_dict in all_eq_dicts:
    mags.append(eq_dict['properties']['mag'])
    lons.append(eq_dict['geometry']['coordinates'][0])
    lats.append(eq_dict['geometry']['coordinates'][1])
    hover_texts.append(eq_dict['properties']['title'])

#Нанесение данных на карту
data = [{
    'type': 'scattergeo',
    'lon': lons,
    'lat': lats,
    'text': hover_texts,
    'marker': {
        'size': [5 * mag for mag in mags],  #Размер и цвет маркера зависит от магнитуды
        'color': mags,                     
        'colorscale': 'Viridis',
        'reversescale': True,               #Чем темнее цвет, тем сильнее землятресение
        'colorbar': {'title': 'Magnitude'},
    },
}]

my_layout = Layout(title=map_title) #Автоматический заголовок

#Карта
fig = {'data': data, 'layout': my_layout}
offline.plot(fig, filename='global_earthquakes.html')

#Задания для отработки пропуска пары
#16.8. Недавние землетрясения
url = 'https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/1.0_day.geojson'

with urlopen(url) as response:
    all_eq_data = json.load(response)

#Сохранение копии данных в файл, чтобы можно было посмотреть их без интернета
with open('recent_eq_data.json', 'w') as f:
    json.dump(all_eq_data, f, indent=4)

#Заголовок из метаданных
map_title = all_eq_data['metadata']['title']

all_eq_dicts = all_eq_data['features']

mags, lons, lats, hover_texts = [], [], [], [] #Списки для хранения данных

for eq_dict in all_eq_dicts:
    mags.append(eq_dict['properties']['mag'])
    lons.append(eq_dict['geometry']['coordinates'][0])
    lats.append(eq_dict['geometry']['coordinates'][1])
    hover_texts.append(eq_dict['properties']['title'])

print('Землетрясений за период:', len(mags))

#Нанесение данных на карту
data = [{
    'type': 'scattergeo',
    'lon': lons,
    'lat': lats,
    'text': hover_texts,
    'marker': {
        'size': [5 * mag for mag in mags],  # размер маркера зависит от магнитуды
        'color': mags,                      # цвет тоже зависит от магнитуды
        'colorscale': 'Viridis',
        'reversescale': True,               # тёмный цвет - самые сильные землетрясения
        'colorbar': {'title': 'Magnitude'},
    },
}]

my_layout = Layout(title=map_title) #автоматический заголовок

#Карта
fig = {'data': data, 'layout': my_layout}
offline.plot(fig, filename='recent_earthquakes.html')

#16.9. Пожары

filename = 'world_fires_1_day.csv'

fire_lats, fire_lons, brights, fire_texts = [], [], [], [] #Списки для хранения данных

with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    lat_index = header_row.index('latitude')
    lon_index = header_row.index('longitude')
    bright_index = header_row.index('brightness')
    date_index = header_row.index('acq_date')

    for row in reader:
        #Проверка ошибок: пропуск строк с пропущенными данными
        try:
            lat = float(row[lat_index])
            lon = float(row[lon_index])
            bright = float(row[bright_index])
        except ValueError:
            print(f"Missing data in row: {row}")
        else:
            fire_lats.append(lat)
            fire_lons.append(lon)
            brights.append(bright)
            fire_texts.append(f"{row[date_index]}, яркость: {bright}")

print('Пожаров на карте:', len(brights))

#Нанесение данных на карту
fire_data = [{
    'type': 'scattergeo',
    'lon': fire_lons,
    'lat': fire_lats,
    'text': fire_texts,
    'marker': {
        'size': [bright / 60 for bright in brights],  # размер маркера зависит от яркости
        'color': brights,                             # цвет тоже зависит от яркости
        'colorscale': 'YlOrRd',
        'colorbar': {'title': 'Brightness (K)'},
    },
}]

fire_layout = Layout(title='Global Fires (last 24 hours)')

#Карта
fire_fig = {'data': fire_data, 'layout': fire_layout}
offline.plot(fire_fig, filename='global_fires.html')