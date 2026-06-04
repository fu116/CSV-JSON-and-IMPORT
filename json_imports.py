import json
# json.Load()
file=open("friends_json.txt" , "r")
file_contents=json.load(file)
file.close()
print(file_contents)
print(file_contents['friends'])
print(file_contents['friends'][0])



cars= [
  {"make" : "ford" , "model": "Fiesta"},
  {"make" :"ford" , "model": "Focus"}
]

# json.dump()
data_file=open("cars_jsondump.txt" , "w")
json.dump(cars ,data_file)
data_file.close()

# json.loads()

# my_json_string='[{"name" : "ALFA ROMEO", "RELEASED" : 1950}]'
# incorrect_car=json.loads(my_json_string)
# print(incorrect_car[0]['name'])