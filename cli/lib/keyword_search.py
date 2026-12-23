
def search_movies(data: dict, query: str) -> list:
    results = []

    for movie in data["movies"]:
        if query.lower() in movie["title"].lower():
            results.append(movie)

    return results[:5]
