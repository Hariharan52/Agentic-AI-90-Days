import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:

    response = requests.get(url, timeout=15)

    print("Status Code : ", response.status_code)

    if response.status_code == 200:

        data = response.json()

        print("\nPost Details")
        print("ID : ", data["id"])
        print("Title : ", data["title"])
        print("Body : ", data["body"])

    else:
        print("API request failed!!!")

except requests.exceptions.RequestException as err:
    print("Error : ", err)