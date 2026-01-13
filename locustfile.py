from faker import Faker
from PIL import Image
import io
from locust import HttpUser, task, SequentialTaskSet, TaskSet, constant_throughput
import random


fake = Faker("ru_RU")

# for _ in range(15):
#     print(fake.email( domain="mpt.ru"))

# image_bytes = fake.image()

# image = Image.open(io.BytesIO(image_bytes))

# image.show()


class StatusVacanciesTests(TaskSet):
   
    @task(5)
    def get_home(self):
        self.client.get("compani/")

    @task
    def add_status_vacancies(self):
        status_vacancies_data = {
            "status_vacancies_name": fake.name()
        }

        self.client.post("api/api/status-vacancies/", data=status_vacancies_data)

class VacansiesTests(TaskSet ):
    
    @task(5)
    def view_vacansii(self):
        self.client.get("vakansii/")

    @task
    def add_vacansii(self):
        vacancies_data = {
            "position": fake.text(max_nb_chars=25),
            "description": fake.text(max_nb_chars=80),  
            "requirements": fake.text(max_nb_chars=80),  
            "company": random.choice([1, 2, 3]),
            "salary_min": fake.random_int(min=5000, max=99998),
            "salary_max": fake.random_int(min=99999, max=999999),
            "city": fake.city(),  
            "category": random.choice(['IT', 'Маркетинг', 'HR']),
            "experience": random.choice(['1-3 года', '3-6 лет', 'от 6 лет']),
            "work_conditions": random.choice([1, 2, 3]),
            "status": random.choice([1, 2]),
            "views": 0,
        }

        self.client.post("api/api/vacancies/", data=vacancies_data)

    @task
    def delete_vacansii(self):
        id = random.randint(1,1000)
        if self.client.get(f"api/api/vacancies/{id}/"):
            self.client.delete( f"api/api/vacancies/{id}/")

class WebsiteUser(HttpUser):
    wait_time = constant_throughput(2)

    tasks = [
        StatusVacanciesTests,
        VacansiesTests
    ]