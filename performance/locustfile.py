from locust import HttpUser, task, between

class CineScopeUser(HttpUser):
    wait_time = between(0.5, 2.0)

    @task(3)
    def get_movies(self):
        self.client.get("/movies", params={"page": 1, "limit": 10})

    @task(1)
    def get_movie_details(self):
        self.client.get("/movies/1", name="/movies/[id]")

    @task(1)
    def get_genres(self):
        with self.client.get("/genres", catch_response=True) as resp:
            if resp.status_code != 200:
                resp.failure(f"Bad status: {resp.status_code}")