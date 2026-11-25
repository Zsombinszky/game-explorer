from api_client import get_game_details, get_popular_games, search_games


def read_game_id() -> int | None:
    try:
        game_id = int(input("Game ID: "))
        if game_id <= 0:
            raise ValueError
        return game_id
    except ValueError:
        print("Enter a positive integer.")
        return None


def show_game_details() -> None:
    game_id = read_game_id()
    if game_id is None:
        return
    game = get_game_details(game_id)
    if game is None:
        return
    print(f"Name: {game.get('name')}")
    print(f"Released: {game.get('released') or 'Unknown'}")
    print(f"Rating: {game.get('rating')}")
    print(f"Metacritic: {game.get('metacritic')}")
    print(f"Average playtime: {game.get('playtime')} hours")
    print("Genres:")
    for genre in game.get("genres") or []:
        print(f"- {genre['name']}")
    print("Data source: https://rawg.io/")


def show_games(games: list[dict] | None) -> None:
    if games is None:
        print("Could not retrieve games.")
        return
    if not games:
        print("No games found.")
        return
    for index, game in enumerate(games, start=1):
        print(f"{index}. {game['name']} (ID: {game['id']})")
        print(f"    Released: {game.get('released') or 'Unknown'}")
        print(f"    Rating: {game.get('rating')}")
    print("Data source: https://rawg.io/")


def handle_search() -> None:
    query = input("Search: ").strip()
    if not query:
        print("Enter a search term")
        return
    show_games(search_games(query))


def show_menu() -> None:
    print("\n=== GAME EXPLORER ===")
    print("1. Search games")
    print("2. Show popular games")
    print("3. Show game details")
    print("4. Exit")


def main() -> None:
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            handle_search()
        elif choice == "2":
            show_games(get_popular_games())
        elif choice == "3":
            show_game_details()
        elif choice == "4":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
