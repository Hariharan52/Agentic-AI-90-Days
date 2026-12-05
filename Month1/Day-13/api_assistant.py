import requests

def get_post(post_id):

    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    try:

        response = requests.get(url)

        response.raise_for_status()

        data = response.json()

        print("\nPost Information")
        print("----------------")
        print("Post ID:", data["id"])
        print("User ID:", data["userId"])
        print("Title:", data["title"])
        print("Body:", data["body"])

    except requests.exceptions.RequestException as error:
        print("API Error:", error)

post_id = int(input("Enter post ID (1-100): "))

if 1 <= post_id <= 100:
    get_post(post_id)

else:
    print("Please enter a number between 1 and 100.")