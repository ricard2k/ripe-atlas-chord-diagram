"""
ripe_atlas.py

Provides functions to interact with the RIPE Atlas Measurements API, including retrieving traceroutes and traceroute results.
"""
def get_traceroute_result(result_url: str):
    """
    Fetch the traceroute result from the given URL.
    Args:
        result_url (str): The URL to fetch traceroute result from.
    Returns:
        dict or None: The parsed JSON result if successful, else None.
    """
    import requests
    try:
        response = requests.get(result_url, timeout=10)
    except requests.RequestException as e:
        print(f"Error fetching traceroute results: {e}")
        return None
    if response.status_code != 200:
        return None
    try:
        return response.json()
    except Exception as e:
        print(f"Error decoding traceroute result JSON: {e}")
        return None

def get_traceroutes(dst_address: str):
    """
    Retrieve traceroute measurements for the specified IP address from RIPE Atlas API.
    Args:
        dst_address (str): The target IP address for traceroute measurements.
    Returns:
        dict or None: The parsed JSON response if successful, else None.
    """
    import requests

    # Define the RIPE Atlas Measurements API endpoint
    endpoint = f"https://atlas.ripe.net/api/v2/measurements?target={dst_address}&type=traceroute"

    # Make the API request
    try:
        response = requests.get(endpoint, timeout=10)
    except requests.RequestException as e:
        print(f"Error fetching traceroutes: {e}")
        return None

    # Check if the request was successful
    if response.status_code != 200:
        return None
    else:
        try:
            return response.json()  # Return the JSON response containing traceroutes
        except Exception as e:
            print(f"Error decoding traceroutes JSON: {e}")
            return None
