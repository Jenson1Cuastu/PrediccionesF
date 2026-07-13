from src.api.client import APIFootballClient


def main() -> None:
    client = APIFootballClient()

    leagues = client.get_leagues()

    print(type(leagues))
    print(leagues.keys())
    print(leagues["results"])
    print(type(leagues["response"]))
    print(len(leagues["response"]))

    for league in leagues["response"]:
        if (league["league"]["name"] == "Premier League") and league["country"]["name"] == "England":
            print(league)


if __name__ == "__main__":
    main()
