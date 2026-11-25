from api_client import get_game_details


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


def show_menu() -> None:
    print("\n=== GAME EXPLORER ===")
    print("1. Show game details")
    print("2. Exit")


def main() -> None:
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            show_game_details()
        elif choice == "2":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
