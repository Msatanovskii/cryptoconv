#Осуществляем импорт необходимых библиотек
import requests
import json
import pprint


#'''создаем переменную "результат",которая получает информацию в формате json после обращения к указанному url и выводим ее через команду print'''
result = requests.get(url="https://open.er-api.com/v6/latest/USD")
data =  json.loads(result.text)
p = pprint.PrettyPrinter (indent=4)#вывод через prettyprint для аккуратного вывода в столбец

p.pprint(data)
