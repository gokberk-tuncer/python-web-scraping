import requests
from bs4 import BeautifulSoup

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}


def html_scrape(url):
    response = requests.get(url, headers=headers, timeout=10)
    return BeautifulSoup(response.content, "html.parser")


def get_fixture():
    fixture = []

    html = html_scrape(
        "https://footballpredictions.net/football-predictions-free-betting-tips"
    )

    matches = html.find_all("div", class_="match-card")

    for index, match in enumerate(matches):
        home_team = (
            match.find("div", class_="home-team")
            .find("div", class_="team-label")  # takım isimleri
            .text.strip()
        )
        away_team = (
            match.find("div", class_="away-team")
            .find("div", class_="team-label")  # takım isimleri
            .text.strip()
        )
        match_url = match.find("a", class_="preview-button").get("href")

        fixture.append(
            {
                "home_team": home_team,
                "away_team": away_team,
                "match_url": match_url,
            }
        )

    return fixture


def get_prediction(match_url):

    html = html_scrape(match_url)
    cards = html.find_all("div", class_="match-steaks-card")
    prediction = None

    for index, card in enumerate(cards):
        if "Correct Score Prediction" in card.text:
            prediction = card.find("div", class_="prediction").text.strip()
            break

    return prediction
