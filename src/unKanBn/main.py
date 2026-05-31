import requests
from user.user import User
class Login:
    def __init__(self, api_key: str, url: str):
        self.url = url.rstrip("/")
        self.api_key = api_key
        self.__try_api_key()
        self._user_module = User(self)

    def __try_api_key(self) -> dict[str, bool]:
        """
        Attempts to establish a connection to the specified API endpoint by making an
        authenticated GET request to retrieve user information.

        :return: A dictionary containing the response data in JSON format from the API
            if the connection is successful. Returns an empty dictionary if any exception
            occurs during the request.
        :rtype: dict[str, str]
        """
        try:
            url = f"{self.url}/api/v1/users/me"
            headers = {"Authorization": f"Bearer {self.api_key}"}

            response = requests.get(url, headers=headers)

           #check the Error Codes
            response.raise_for_status()

            return {"ok": True}
        except requests.exceptions.RequestException as e:
            return {"ok": False}

    def get_user_profile(self) -> str:
        """Get the User Profile"""
        return self._user_module.get_user_profile()