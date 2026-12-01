import requests
import os

from dotenv import load_dotenv
from core.settings.environments import Environment


class APIClient:
    def __init__(self, token=None):
        environment_str = os.getenv('ENVIRONMENT')
        try:
            environment = Environment(environment_str)
        except KeyError:
            raise ValueError(f"Unsupported environment value: {environment_str}")

        self.base_url = self.get_base_url(environment)
        self.headers = {
            "Content-Type": "application/json"
        }