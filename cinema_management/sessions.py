def add_session(sessions, movies, halls):
    if len(movies) == 0 or len(halls) == 0:
        print("Сначала добавь фильмы и залы")
        return

    print("Фильмы:")
    for m in movies:
        print(m["id"], "-", m["title"])

    try:
        movie_id = int(input("ID фильма: "))
        hall_id = int(input("ID зала: "))
    except ValueError:
        print("Введи число")
        return

    movie_ok = False
    hall_ok = False

    for m in movies:
        if m["id"] == movie_id:
            movie_ok = True

    for h in halls:
        if h["id"] == hall_id:
            hall_ok = True

    if not movie_ok:
        print("Такого фильма нет")
        return

    if not hall_ok:
        print("Такого зала нет")
        return

    date = input("Дата сеанса: ")
    time = input("Время сеанса: ")

    if date.strip() == "" or time.strip() == "":
        print("Заполни дату и время")
        return

    session_id = 1

    for s in sessions:
        if s["id"] >= session_id:
            session_id = s["id"] + 1

    session = {
        "id": session_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    }

    sessions.append(session)
    print("Сеанс добавлен")


def show_sessions(sessions):
    if len(sessions) == 0:
        print("Сеансов пока нет")
        return

    for s in sessions:
        print("ID:", s["id"])
        print("Фильм:", s["movie_id"])
        print("Зал:", s["hall_id"])
        print("Дата:", s["date"])
        print("Время:", s["time"])
        print("----------------")


def delete_session(sessions):
    if len(sessions) == 0:
        print("Сеансов нет")
        return

    for s in sessions:
        print(s["id"], "- Фильм:", s["movie_id"], "Дата:", s["date"], "Время:", s["time"])

    try:
        session_id = int(input("ID сеанса для удаления: "))
    except ValueError:
        print("Введи число")
        return

    for s in sessions:
        if s["id"] == session_id:
            sessions.remove(s)
            print("Сеанс удалён")
            return

    print("Такого сеанса нет")