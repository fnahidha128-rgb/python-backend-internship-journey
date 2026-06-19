class HTTPError(Exception):
    pass


tasks = {
    1: {
        "title": "Study Python"
    },

    2: {
        "title": "Exercise"
    }
}


def get_or_404(collection, task_id):

    if task_id not in collection:
        raise HTTPError("404 Not Found")

    return collection[task_id]


try:
    print(get_or_404(tasks, 1))
    print(get_or_404(tasks, 10))

except HTTPError as e:
    print(e)