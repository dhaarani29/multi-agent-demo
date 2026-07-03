import requests

# Function to fetch a random quote from the quotable API
def get_quote():
    # Fetch a random quote from the quotable API
    response = requests.get("https://api.quotable.io/random")
    
    # Check if the request was successful
    if response.status_code == 200:
        quote_data = response.json()
        return f'"{quote_data["content"]}" - {quote_data["author"]}'
    else:
        return "Could not fetch a quote at this time."