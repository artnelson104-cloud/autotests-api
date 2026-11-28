import json

json_data = '{"name": "Иван", "age": 30,"is_student": false}'
parsed_json = json.loads(json_data)

print(parsed_json)

data = {
    'name': 'Мария',
    'age': 25,
    'is_student': True,
}
json_str = json.dumps(data, indent=4)
print(json_str, type(json_str))

with open("json_example.json", "r", encoding="utf-8") as f:
    read_data = json.load(f)
    print(read_data)

with open("json_user.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4, ensure_ascii=False)