"""Douyin hot content client"""
import json
from requests import Response
from utils import logger, request_session


HOT_SEARCH_URL = 'https://aweme.snssdk.com/aweme/v1/hot/search/list/'
HOT_STAR_URL = 'https://aweme.snssdk.com/aweme/v1/hotsearch/star/billboard/'
HOT_LIVE_URL = 'https://webcast.amemv.com/webcast/ranklist/hot/'
BRAND_CATEGORY_URL = 'https://aweme.snssdk.com/aweme/v1/hotsearch/brand/category/'
HOT_BRAND_URL = 'https://aweme.snssdk.com/aweme/v1/hotsearch/brand/billboard/'
HOT_MUSIC_URL = 'https://aweme.snssdk.com/aweme/v1/chart/music/list/'

HEADERS = {
    'user-agent': 'okhttp3'
}

QUERIES = {
    'device_platform': 'android',
    'version_name': '13.2.0',
    'version_code': '130200',
    'aid': '1128'
}


class Douyin:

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
                resp = s.get(HOT_SEARCH_URL, params=QUERIES)
                obj = json.loads(resp.text)
                word_list = obj['data']['word_list']
                items = [item for item in word_list]
        except:
            logger.exception('get hot search failed')
        return (items, resp)

    def get_hot_star(self):
        """
        Get hot stars
        
        Returns:
            tuple: (items, response) where items is a list of hot star items
        """
        items = []
        resp = None
        try:
            with request_session(headers=HEADERS) as s:
                resp = s.get(HOT_STAR_URL, params=QUERIES)
                obj = json.loads(resp.text)
                user_list = obj['user_list']
                items = [item for item in user_list]
        except:
            logger.exception('get hot star failed')
        return (items, resp)

    def get_hot_live(self):
        """
        Get hot live streams
        
        Returns:
            tuple: (items, response) where items is a list of hot live items
        """
        items = []
        resp = None
        try:
            with request_session(headers=HEADERS) as s:
                resp = s.get(HOT_LIVE_URL, params=QUERIES)
                obj = json.loads(resp.text)
                ranks = obj['data']['ranks']
                items = [item for item in ranks]
        except:
            logger.exception('get hot live failed')
        return (items, resp)

    def get_brand_category(self):
        """
        Get brand categories
        
        Returns:
            tuple: (items, response) where items is a list of brand categories
        """
        items = []
        resp = None
        try:
            with request_session(headers=HEADERS) as s:
                resp = s.get(BRAND_CATEGORY_URL, params=QUERIES)
                obj = json.loads(resp.text)
                category_list = obj['category_list']
                items = [item for item in category_list]
        except:
            logger.exception('get brand category failed')
        return (items, resp)

    def get_hot_brand(self, category: int):
        """
        Get hot brands for a category
        
        Args:
            category: Category ID
            
        Returns:
            tuple: (items, response) where items is a list of hot brands
        """
        items = []
        resp = None
        try:
            with request_session(headers=HEADERS) as s:
                params = QUERIES.copy()
                params.update({'category_id': str(category)})
                resp = s.get(HOT_BRAND_URL, params=params)
                obj = json.loads(resp.text)
                brand_list = obj['brand_list']
                items = [item for item in brand_list]
        except:
            logger.exception('get hot brand failed')
        return (items, resp)

    def get_hot_music(self):
        """
        Get hot music
        
        Returns:
            tuple: (items, response) where items is a list of hot music items
        """
        items = []
        resp = None
        try:
            with request_session(headers=HEADERS) as s:
                params = QUERIES.copy()
                params.update(
                    {'chart_id': '6853972723954146568', 'count': '100'})
                resp = s.get(HOT_MUSIC_URL, params=params)
                obj = json.loads(resp.text)
                music_list = obj['music_list']
                items = [item for item in music_list]
        except:
            logger.exception('get hot music failed')
        return (items, resp)
