
import json
# parsing json sting a python dictionary
json_string = '{"name": "Kiran","age":30,"city" : "hyderabad"}'
parsed_data = json.loads(json_string)
print(parsed_data)

# coverting python dictionary to json string
parsed_string = json.dumps(parsed_data,indent = 4)
print(parsed_string)

# parsing json file
with(open("data.json") as file):
    data = json.load(file)
    print(data)