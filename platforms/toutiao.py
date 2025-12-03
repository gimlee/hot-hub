"""Toutiao hot search client"""
from utils import logger, request_session


HOT_URL = "https://i-lq.snssdk.com/api/feed/hotboard_online/v1/"


class Toutiao:

    def get_hot_search(self):
        """
        Get hot search topics
        
        Returns:
            tuple: (items, response) where items is a list of hot search items
        """
        items = []
        resp = None
        try:
            with request_session() as s:
                params = {'category': 'hotboard_online',
                          'count': '50'}
                resp = s.get(HOT_URL, params=params)
                obj = resp.json()
                items = obj['data']
        except:
            logger.exception('get hot search failed')
        return (items, resp)
