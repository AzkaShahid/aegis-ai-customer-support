import requests


def get_customer(customer_id):
    url = f"https://jsonplaceholder.typicode.com/users/{customer_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print("API request timed out")

    except requests.exceptions.HTTPError as error:
        print("HTTP error:", error)

    except requests.exceptions.RequestException as error:
        print("Network error:", error)

    return None

# def create_support_ticket(ticket):
#     url = "https://jsonplaceholder.typicode.com/posts"

#     response = requests.post(
#         url,
#         json=ticket,
#         timeout=10
#     )

#     response.raise_for_status()

#     return response.json()