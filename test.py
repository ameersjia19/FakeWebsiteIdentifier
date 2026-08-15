import requests

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    r = requests.get(
        "https://google.com",
        headers=headers,
        timeout=10
    )

    print("Success")
    print(r.status_code)

except Exception as e:
    print(e)