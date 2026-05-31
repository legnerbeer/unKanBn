import requests
from requests.exceptions import RequestException
from util.helper import create_error_envelope, create_success_envelope

class User:
    def __init__(self, root):
        self.root = root

    def get_user_profile(self) -> str:
        """
        Fetches the profile information of the currently authenticated user.

        The function makes an HTTP GET request to the user profile endpoint of the API,
        using the provided `root` object for the base URL and API key. The response is
        parsed and returned either as a success envelope or an error envelope,
        depending on the outcome of the request.

        :param self: The instance of the class containing this method, providing access
            to the root object.

        :return: A success envelope containing the parsed JSON response if successful,
            or an error envelope in case of a network error or an HTTP error.
        :rtype: str
        """
        url = f"{self.root.url}/api/v1/users/me"
        headers = {"Authorization": f"Bearer {self.root.api_key}"}

        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            return create_success_envelope(response.json())

        except RequestException as e:

            if e.response is not None:
                return create_error_envelope(e.response.json())


            return create_error_envelope({
                "message": "Server not reachable.",
                "data": {"code": "NETWORK_ERROR", "httpStatus": 503}
            })
