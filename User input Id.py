import random

def create_user_id():
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    height = input("Enter your height in cm: ")
    weight = input("Enter your weight in kg: ")
    job = input("Enter your job title: ")

    profile = {
        "name": name,
        "age": age,
        "height": height,
        "weight": weight,
        "job": job
    }

    initial_profile = profile.copy()
    initial_id = random.randint(1000, 9999)
    profile["profile_id"] = "This is your initial profile ID: " + str(initial_id)

    return profile

if __name__ == "__main__":
    user_profile = create_user_id()

    print("User Profile:")
    for key, value in user_profile.items():
        print(f"{key}: {value}")