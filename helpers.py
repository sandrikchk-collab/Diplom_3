import random
import string

import allure
import requests

from data import Urls

TIMEOUT = 60


def generate_random_string(length=10):
    return ''.join(random.choices(string.ascii_lowercase, k=length))


@allure.step('Создать пользователя через API')
def create_user():
    user = {
        'email': f'{generate_random_string()}@example.com',
        'password': generate_random_string(),
        'name': generate_random_string(),
    }
    response = requests.post(Urls.API_REGISTER, json=user, timeout=TIMEOUT)
    return {**user, 'access_token': response.json()['accessToken']}


@allure.step('Удалить пользователя через API')
def delete_user(access_token):
    requests.delete(Urls.API_USER, headers={'Authorization': access_token}, timeout=TIMEOUT)
