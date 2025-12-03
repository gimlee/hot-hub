"""Zhihu hot search, questions, and videos client"""
import json
from bs4 import BeautifulSoup
from utils import logger, request_session


HOT_SEARCH_URL = 'https://www.zhihu.com/api/v4/search/top_search'
HOT_QUESTION_URL = 'https://www.zhihu.com/api/v3/feed/topstory/hot-lists/total?limit=50'
HOT_VIDEO_URL = 'https://www.zhihu.com/api/v3/feed/topstory/hot-lists/zvideo?limit=50'
HOT_SEARCH_URL2 = 'https://www.zhihu.com/topsearch'

HEADERS = {
    'x-api-version': '3.0.76',
    'user-agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1'
}


def cnsafe_json(string: str):
    """Convert JSON string to Chinese-safe format"""
    return json.dumps(json.loads(string), ensure_ascii=False)


class Zhihu:

    def get_hot_search(self):
        """
        Get hot searches
        
        Returns:
            tuple: (items, response) where items is a list of hot search items
        """
        items = []
        resp = None
        try:
            with request_session(headers=HEADERS) as s:
                resp = s.get(HOT_SEARCH_URL2)
                soup = BeautifulSoup(resp.text, features='html.parser')
                script = soup.find(
                    'script', type='text/json', id='js-initialData')
                if script:
                    obj = json.loads(script.string)
                    items = obj['initialState']['topsearch']['data']
        except:
            logger.exception('get hot search failed')
        return (items, resp)

    def get_hot_question(self):
        """
        Get hot questions
        
        Returns:
            tuple: (items, response) where items is a list of hot question items
        """
        items = []
        resp = None
        try:
            with request_session(headers=HEADERS) as s:
                resp = s.get(HOT_QUESTION_URL)
                obj = resp.json()
                items = obj['data']
        except:
            logger.exception('get hot question failed')
        return (items, resp)

    def get_hot_video(self):
        """
        Get hot videos
        
        Returns:
            tuple: (items, response) where items is a list of hot video items
        """
        items = []
        resp = None
        try:
            with request_session(headers=HEADERS) as s:
                resp = s.get(HOT_VIDEO_URL)
                items = resp.json()['data']
        except:
            logger.exception('get hot video failed')
        return (items, resp)
