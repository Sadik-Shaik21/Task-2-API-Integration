import requests

def fetch_users():
    # API URL
    url = "https://jsonplaceholder.typicode.com/users"

    try:
        print("Fetching data from API...\n")

        # Send GET request to API
        response = requests.get(url)

        # Raise error if request fails
        response.raise_for_status()

        # Convert JSON response to Python data
        users = response.json()

        print("Users List:\n")

        # Display all users
        for user in users:
            print(f"ID: {user['id']}")
            print(f"Name: {user['name']}")
            print(f"Email: {user['email']}")
            print("-" * 30)

        # Search functionality
        search_name = input("\nEnter name to search: ").lower()

        found = False

        # Search user by name
        for user in users:
            if search_name in user['name'].lower():
                print("\nUser Found:")
                print(f"ID: {user['id']}")
                print(f"Name: {user['name']}")
                print(f"Email: {user['email']}")
                found = True

        # If no user found
        if not found:
            print("No user found with that name.")

    # Handle API request errors
    except requests.exceptions.RequestException as e:
        print("API Request Error:", e)

# Run the function
fetch_users()