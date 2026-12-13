import requests
student = {
    "name": input("Enter name: "),
    "age": int(input("Enter age: ")),
    "cgpa": float(input("Enter CGPA: "))
}
try :
    response = requests.post( "https://jsonplaceholder.typicode.com/users",
    json = student                         
                             )
    response.raise_for_status()
    print(response.status_code)
    print(response.json())
except requests.exceptions.RequestException as e :
    print("error",e)

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection failed")

except requests.exceptions.HTTPError:
    print("HTTP error occurred")

except requests.exceptions.RequestException:
    print("Something went wrong")
print(data[0]["name"])
print(data[0]["email"])
print(data[1]["name"])
print(data[1]["email"])
print(data[2]["name"])
print(data[2]["email"])
