"""Weibo hot search and topics client"""
from utils import logger, request_session


HOT_SEARCH_URL = "https://m.weibo.cn/api/container/getIndex"

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1',
}


class Weibo:

    def get_hot_search(self):
        """
        Get hot search topics
        
        Returns:
            tuple: (items, response) where items is a list of hot search items
        """
        items = []
        resp = None
        try:
            with request_session(headers=HEADERS) as s:
                payload = {
                    "containerid": "106003type%3D25%26t%3D3%26disable_hot%3D1%26filter_type%3Drealtimehot",
                    "extparam": "filter_type%3Drealtimehot%26mi_cid%3D100103%26pos%3D0_0%26c_type%3D30%26display_time%3D1550505541",
                    "luicode": "10000011",
                    "lfid": "231583",
                }
                resp = s.get(HOT_SEARCH_URL, params=payload)
                j = resp.json()
                if j["ok"] == 1:
                    cards = j["data"]["cards"]
                    if cards:
                        items = cards[0]["card_group"]
        except:
            logger.exception('get hot search failed')
        return (items, resp)

    def get_hot_topic(self):
        """
        Get hot topics
        
        Returns:
            tuple: (items, response) where items is a list of hot topic items
        """
        items = []
        resp = None
        try:
            with request_session(headers=HEADERS) as s:
                payload = {
                    "containerid": "231648_-_4",
                    "extparam": "seat%3D1%26position%3D%255B%255D%26dgr%3D0%26display_time%3D1650872180%26pre_seqid%3D16508721809380183149353",
                    "luicode": "10000011",
                    "lfid": "231648_-_1",
                }
                resp = s.get(HOT_SEARCH_URL, params=payload)
                j = resp.json()
                if j["ok"] == 1:
                    cards = j["data"]["cards"]
                    if cards:
                        items = cards[0]["card_group"]
        except:
            logger.exception('get hot topic failed')
        return (items, resp)
