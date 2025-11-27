import utils
API_url = "https://animepahe.si/api"
def get_episodes(anime_id, cookies=None):
    session = utils.create_session(cookies)
    episodes = []
    page = 1
    while True:
        params = {
            "m":"release",
            "id": anime_id,
            "sort": "episode_asc",
            "page": page
        }
        response = session.get(API_url,params=params)
        data = response.json()
        print(data)             #temporary error checking
        for ep in data.get("data",[]):
            episodes.append({
                "episode":ep.get("episode"),
                "id":ep.get("id")
            })
        last_page = data.get("last_page",1)
        if page>=last_page:
            break
        page += 1
    return episodes