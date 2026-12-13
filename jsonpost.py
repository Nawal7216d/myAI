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
