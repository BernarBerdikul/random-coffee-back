import requests
import json

# Базовый URL API
BASE_URL = "http://127.0.0.1:8000"


def test_random_coffee_api():
    print("=== Тестирование Random Coffee API ===\n")

    # 1. Получить список всех сотрудников
    print("1. Получаем список всех сотрудников:")
    response = requests.get(f"{BASE_URL}/employees")
    print(f"Status: {response.status_code}")
    employees = response.json()
    print(f"Количество сотрудников: {len(employees)}")
    print(f"Первый сотрудник: {json.dumps(employees[0], indent=2, ensure_ascii=False)}")
    print()

    # Получаем ID всех сотрудников для тестирования
    all_employee_ids = [emp['id'] for emp in employees]

    # 2. Создаем перемешивание для всех сотрудников по группам по 3 человека
    print("2. Создаем перемешивание всех сотрудников по группам по 3 человека:")
    shuffle_request = {
        "employee_ids": all_employee_ids,
        "group_size": 3
    }
    response = requests.post(f"{BASE_URL}/shuffle", json=shuffle_request)
    print(f"Status: {response.status_code}")
    shuffle_result = response.json()
    print(f"Результат перемешивания:")
    print(f"Количество групп: {len(shuffle_result['groups'])}")
    print(f"Seed: {shuffle_result['seed']}")
    print(f"Timestamp: {shuffle_result['at']}")
    print(f"Группы: {json.dumps(shuffle_result['groups'], indent=2, ensure_ascii=False)}")
    print()

    # 3. Создаем еще одно перемешивание для части сотрудников по 2 человека
    print("3. Создаем перемешивание первых 8 сотрудников по группам по 2 человека:")
    shuffle_request_2 = {
        "employee_ids": all_employee_ids[:8],
        "group_size": 2
    }
    response = requests.post(f"{BASE_URL}/shuffle", json=shuffle_request_2)
    print(f"Status: {response.status_code}")
    shuffle_result_2 = response.json()
    print(f"Результат перемешивания:")
    print(f"Количество групп: {len(shuffle_result_2['groups'])}")
    print(f"Seed: {shuffle_result_2['seed']}")
    print(f"Группы: {json.dumps(shuffle_result_2['groups'], indent=2, ensure_ascii=False)}")
    print()

    # 4. Создаем перемешивание только 2 сотрудников
    print("4. Создаем перемешивание только 2 сотрудников:")
    shuffle_request_3 = {
        "employee_ids": ["e1", "e2"],
        "group_size": 2
    }
    response = requests.post(f"{BASE_URL}/shuffle", json=shuffle_request_3)
    print(f"Status: {response.status_code}")
    shuffle_result_3 = response.json()
    print(f"Результат перемешивания:")
    print(f"Группы: {json.dumps(shuffle_result_3['groups'], indent=2, ensure_ascii=False)}")
    print()

    # 5. Получаем историю всех перемешиваний
    print("5. Получаем историю всех перемешиваний:")
    response = requests.get(f"{BASE_URL}/shuffle/history")
    print(f"Status: {response.status_code}")
    history = response.json()
    print(f"Количество записей в истории: {len(history)}")
    print(f"История перемешиваний:")
    print(json.dumps(history, indent=2, ensure_ascii=False))
    print()

    # 6. Тестируем ошибку с несуществующими сотрудниками
    print("6. Тестируем ошибку с несуществующими сотрудниками:")
    invalid_request = {
        "employee_ids": ["e1", "e99", "e100"],
        "group_size": 2
    }
    response = requests.post(f"{BASE_URL}/shuffle", json=invalid_request)
    print(f"Status: {response.status_code}")
    print(f"Ошибка: {response.json()}")
    print()


def test_specific_endpoints():
    print("=== Тестирование отдельных эндпоинтов ===\n")

    # Проверяем главную страницу
    print("Главная страница:")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print()


if __name__ == "__main__":
    try:
        test_specific_endpoints()
        test_random_coffee_api()
    except requests.exceptions.ConnectionError:
        print("Ошибка: Не удается подключиться к серверу.")
        print("Убедитесь, что сервер запущен на http://127.0.0.1:8000")
