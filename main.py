from bs4 import BeautifulSoup
import requests

responses = requests.get("https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")

soup = BeautifulSoup(responses.text, "html.parser")
movieTitles = soup.find_all(name="h3", class_="title")
movies = []
for movie in movieTitles:
    movies.append(movie.getText())

movies.reverse()

for m in movies:
    print(m)

with open("movies.txt", "w", encoding="utf-8") as file:
    for movie in movies:
        file.write(movie + "\n")

