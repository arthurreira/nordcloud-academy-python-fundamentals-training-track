import requests

r = requests.get('https://jsonplaceholder.typicode.com/users')
r.status_code 
200
response = r.json()
with open("users_data_fetched.txt", "w") as file:
    file.write("Hello, this is a new text file.\n")
    file.write("Created using open() in write mode.\n")
    for user in response:
        file.write(f"Nimi :{user['name']} Email : ({user['email']}) address : ({user['address']['street']}, {user['address']['city']})\n")
        file.write("\n")