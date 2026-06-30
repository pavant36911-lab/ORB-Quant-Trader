import upstox_client
from config import ACCESS_TOKEN

configuration = upstox_client.Configuration()
configuration.access_token = ACCESS_TOKEN

api_client = upstox_client.ApiClient(configuration)

user_api = upstox_client.UserApi(api_client)

try:
    profile = user_api.get_profile("2.0")
    print(profile)
except Exception as e:
    print("Error:", e)