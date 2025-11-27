import requests
def create_session(cookies=None):
        session = requests.Session()
        session.headers.update({
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/109.0",
            "Referer": "https://animepahe.si/",
            "Accept": "application/json, text/javascript, */*; q=0.01",
        })
        if cookies:
            session.headers.update({"Cookie":cookies})
        return session