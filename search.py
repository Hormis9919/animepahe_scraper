import utils
API_url = "https://animepahe.si/api/"
def search_anime(query,cookies=None):
        session = utils.create_session(cookies)
        params = {"m":"search","q":query}
        response = session.get(API_url,params=params)
        
        data = response.json()
        results = []
        for item in data.get("data",[]):
            title = item.get("title","Unnande undi")
            anime_id = item.get("id")
            slug = item.get("slug")
            url = f"https://animepahe.si/{slug}" if slug else f"https://animepahe.si/{anime_id}"
            results.append({
                  "title": title,
                  "id" : anime_id,
                  "slug" : slug,
                  "url" : url
            })
        return results
