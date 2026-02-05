from fixture import get_fixture, get_prediction

fixtures = get_fixture()

for index, fixture in enumerate(fixtures):
    print(f"{index + 1}. {fixture['home_team']} vs {fixture['away_team']}")

while True:
    print("\n--\n")
    selection = input("Maç numarası: ")

    if selection == "q":
        break

    try:
        match = fixtures[int(selection) - 1]
        prediction = get_prediction(match["match_url"])
        print(f"{match['home_team']} vs {match['away_team']} / Tahmin: {prediction}")
    except:
        print("Bir şeyler ters gitti")
