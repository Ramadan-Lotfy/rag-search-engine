
def search_movies(data: dict, query: str) -> list:
    results = []

    for movie in data["movies"]:
        if query in movie["title"]:
            results.append(movie)

    return results[:5]
