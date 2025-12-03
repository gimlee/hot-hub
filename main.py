"""
Unified hot-hub entry point
Executes all platform tasks with error handling
"""
import os
import time
import urllib.parse
from requests import Response

from utils import logger, current_time, current_date, write_text
from platforms import GitHub, Since, Toutiao, Weibo, Zhihu, Douyin


# ==================== GitHub Runner ====================

def run_github():
    """Run GitHub trending task"""
    platform = 'github'
    logger.info(f'Starting {platform} task...')
    
    try:
        def generate_readme(daily, weekly, monthly):
            def li(item):
                href = item['href']
                url = item['url']
                description = item['description']
                language = item['language']
                stars = item['stars']
                folks = item['folks']
                recent_stars = item['recent_stars']
                title = href[1:].replace('/', ' / ')
                return f'1. [{title}]({url})\n    - {description}\n    - language: **{language}** &nbsp;&nbsp; stars: **{stars}** &nbsp;&nbsp; folks: **{folks}**  &nbsp;&nbsp; `{recent_stars}`\n'

            dailyMd = '暂无数据'
            if daily:
                dailyMd = '\n'.join([li(item) for item in daily])
            weeklyMd = '暂无数据'
            if weekly:
                weeklyMd = '\n'.join([li(item) for item in weekly])
            monthlyMd = '暂无数据'
            if monthly:
                monthlyMd = '\n'.join([li(item) for item in monthly])

            # Read template
            template_file = os.path.join('templates', platform, 'README.md')
            with open(template_file, encoding='utf-8') as f:
                readme = f.read()

            readme = readme.replace("{updateTime}", current_time())
            readme = readme.replace("{dailyRepositories}", dailyMd)
            readme = readme.replace("{weeklyRepositories}", weeklyMd)
            readme = readme.replace("{monthlyRepositories}", monthlyMd)
            return readme

        def generate_archive_md(daily, weekly, monthly):
            def li(item):
                href = item['href']
                url = item['url']
                description = item['description']
                language = item['language']
                stars = item['stars']
                folks = item['folks']
                recent_stars = item['recent_stars']
                title = href[1:].replace('/', ' / ')
                return f'1. [{title}]({url})\n    - {description}\n    - language: **{language}** &nbsp;&nbsp; stars: **{stars}** &nbsp;&nbsp; folks: **{folks}**  &nbsp;&nbsp; `{recent_stars}`\n'

            dailyMd = '暂无数据'
            if daily:
                dailyMd = '\n'.join([li(item) for item in daily])
            weeklyMd = '暂无数据'
            if weekly:
                weeklyMd = '\n'.join([li(item) for item in weekly])
            monthlyMd = '暂无数据'
            if monthly:
                monthlyMd = '\n'.join([li(item) for item in monthly])

            # Read template
            template_file = os.path.join('templates', platform, 'archive.md')
            with open(template_file, encoding='utf-8') as f:
                readme = f.read()

            readme = readme.replace("{updateTime}", current_time())
            readme = readme.replace("{dailyRepositories}", dailyMd)
            readme = readme.replace("{weeklyRepositories}", weeklyMd)
            readme = readme.replace("{monthlyRepositories}", monthlyMd)
            return readme

        github = GitHub()
        daily, _ = github.get_trending_repository(Since.daily)
        weekly, _ = github.get_trending_repository(Since.weekly)
        monthly, _ = github.get_trending_repository(Since.monthly)

        # Generate and save README
        readme = generate_readme(daily, weekly, monthly)
        readme_file = os.path.join('outputs', platform, 'README.md')
        write_text(readme_file, readme)

        # Generate and save archive
        archive_md = generate_archive_md(daily, weekly, monthly)
        archive_file = os.path.join('outputs', platform, 'archives', f'{current_date()}.md')
        write_text(archive_file, archive_md)

        logger.info(f'✓ {platform} task completed successfully')
    except Exception as e:
        logger.exception(f'✗ {platform} task failed: {e}')


# ==================== Toutiao Runner ====================

def run_toutiao():
    """Run Toutiao hot search task"""
    platform = 'toutiao'
    logger.info(f'Starting {platform} task...')
    
    try:
        def generate_md(items, template_name):
            import json
            
            def search(item):
                content = json.loads(item['content'])
                title = content['raw_data']['title']
                url = f'https://so.toutiao.com/search?keyword={urllib.parse.quote(title)}'
                return f'1. [{title}]({url})'

            searchMd = '暂无数据'
            if items:
                searchMd = '\n'.join([search(item) for item in items])

            template_file = os.path.join('templates', platform, template_name)
            with open(template_file, encoding='utf-8') as f:
                md = f.read()

            md = md.replace("{updateTime}", current_time())
            md = md.replace("{searches}", searchMd)
            return md

        toutiao = Toutiao()
        searches, resp = toutiao.get_hot_search()

        # Save raw response
        if resp:
            raw_file = os.path.join('outputs', platform, 'raw', f'{current_date()}.json')
            write_text(raw_file, resp.text)

        # Generate and save README
        readme = generate_md(searches, 'README.md')
        readme_file = os.path.join('outputs', platform, 'README.md')
        write_text(readme_file, readme)

        # Generate and save archive
        archive_md = generate_md(searches, 'archive.md')
        archive_file = os.path.join('outputs', platform, 'archives', f'{current_date()}.md')
        write_text(archive_file, archive_md)

        logger.info(f'✓ {platform} task completed successfully')
    except Exception as e:
        logger.exception(f'✗ {platform} task failed: {e}')


# ==================== Weibo Runner ====================

def run_weibo():
    """Run Weibo hot search and topics task"""
    platform = 'weibo'
    logger.info(f'Starting {platform} task...')
    
    try:
        def generate_md(searches, topics, template_name):
            def search(item):
                return f'1. [{item["desc"]}]({item["scheme"]})'

            def topic(item):
                detail = ''
                if 'card_expand' in item:
                    if 'content' in item['card_expand']:
                        detail = item['card_expand']['content']
                return f'1. [{item["title_sub"]}]({item["scheme"]})\n    - {detail}\n'

            searchMd = '暂无数据'
            if searches:
                searchMd = '\n'.join([search(item) for item in searches])

            topicMd = '暂无数据'
            if topics:
                topicMd = '\n'.join([topic(item) for item in topics])

            template_file = os.path.join('templates', platform, template_name)
            with open(template_file, encoding='utf-8') as f:
                readme = f.read()

            readme = readme.replace("{updateTime}", current_time())
            readme = readme.replace("{searches}", searchMd)
            readme = readme.replace("{topics}", topicMd)
            return readme

        weibo = Weibo()
        searches, resp1 = weibo.get_hot_search()
        if resp1:
            raw_file = os.path.join('outputs', platform, 'raw', f'hot-search-{current_date()}.json')
            write_text(raw_file, resp1.text)

        topics, resp2 = weibo.get_hot_topic()
        if resp2:
            raw_file = os.path.join('outputs', platform, 'raw', f'hot-topic-{current_date()}.json')
            write_text(raw_file, resp2.text)

        # Generate and save README
        readme = generate_md(searches, topics, 'README.md')
        readme_file = os.path.join('outputs', platform, 'README.md')
        write_text(readme_file, readme)

        # Generate and save archive
        archive_md = generate_md(searches, topics, 'archive.md')
        archive_file = os.path.join('outputs', platform, 'archives', f'{current_date()}.md')
        write_text(archive_file, archive_md)

        logger.info(f'✓ {platform} task completed successfully')
    except Exception as e:
        logger.exception(f'✗ {platform} task failed: {e}')


# ==================== Zhihu Runner ====================

def run_zhihu():
    """Run Zhihu hot search, questions, and videos task"""
    platform = 'zhihu'
    logger.info(f'Starting {platform} task...')
    
    try:
        from platforms.zhihu import cnsafe_json
        
        def generate_md(searches, questions, videos, template_name):
            def search(item):
                title = item['queryDisplay']
                q = urllib.parse.quote(item['realQuery'])
                url = f'https://www.zhihu.com/search?q={q}'
                return f'1. [{title}]({url})'

            def question(item):
                target = item['target']
                title = target['title_area']['text']
                url = target['link']['url']
                return f'1. [{title}]({url})'

            def video(item):
                target = item['target']
                title = target['title_area']['text']
                url = target['link']['url']
                return f'1. [{title}]({url})'

            searchMd = '暂无数据'
            if searches:
                searchMd = '\n'.join([search(item) for item in searches])

            questionMd = '暂无数据'
            if questions:
                questionMd = '\n'.join([question(item) for item in questions])

            videoMd = '暂无数据'
            if videos:
                videoMd = '\n'.join([video(item) for item in videos])

            template_file = os.path.join('templates', platform, template_name)
            with open(template_file, encoding='utf-8') as f:
                md = f.read()

            md = md.replace("{updateTime}", current_time())
            md = md.replace("{searches}", searchMd)
            md = md.replace("{questions}", questionMd)
            md = md.replace("{videos}", videoMd)
            return md

        zhihu = Zhihu()
        searches, resp1 = zhihu.get_hot_search()
        if resp1:
            raw_file = os.path.join('outputs', platform, 'raw', f'hot-search-{current_date()}.html')
            write_text(raw_file, resp1.text)

        questions, resp2 = zhihu.get_hot_question()
        if resp2:
            text = cnsafe_json(resp2.text)
            raw_file = os.path.join('outputs', platform, 'raw', f'hot-question-{current_date()}.json')
            write_text(raw_file, text)

        videos, resp3 = zhihu.get_hot_video()
        if resp3:
            text = cnsafe_json(resp3.text)
            raw_file = os.path.join('outputs', platform, 'raw', f'hot-video-{current_date()}.json')
            write_text(raw_file, text)

        # Generate and save README
        readme = generate_md(searches, questions, videos, 'README.md')
        readme_file = os.path.join('outputs', platform, 'README.md')
        write_text(readme_file, readme)

        # Generate and save archive
        archive_md = generate_md(searches, questions, videos, 'archive.md')
        archive_file = os.path.join('outputs', platform, 'archives', f'{current_date()}.md')
        write_text(archive_file, archive_md)

        logger.info(f'✓ {platform} task completed successfully')
    except Exception as e:
        logger.exception(f'✗ {platform} task failed: {e}')


# ==================== Douyin Runner ====================

def run_douyin():
    """Run Douyin hot content task"""
    platform = 'douyin'
    logger.info(f'Starting {platform} task...')
    
    try:
        def generate_brand_table_md(brand_map):
            fake_brand = {'name': '-'}

            def column(item):
                if item is fake_brand:
                    return fake_brand['name']
                name = item['name']
                key = urllib.parse.quote(name)
                search_url = f'https://www.baidu.com/s?wd={key}'
                return f'[{name}]({search_url})'

            def ensure_same_len(brand_map):
                max_len = 0
                for category in brand_map:
                    max_len = max(max_len, len(brand_map[category]))
                for category in brand_map:
                    brands = brand_map[category]
                    if len(brands) < max_len:
                        brands.extend([fake_brand for _ in range(max_len-len(brands))])
                return max_len

            max_len = ensure_same_len(brand_map)

            # Table header
            table_header = '|'
            for category in brand_map:
                table_header += f' {category} |'
            table_header += '\n'
            table_header += '|'
            for _ in range(len(brand_map)):
                table_header += ' --- |'
            
            # Table rows
            table_rows = ''
            for i in range(max_len):
                row = '|'
                for category in brand_map:
                    brands = brand_map[category]
                    row += f' {column(brands[i])} |'
                table_rows += row + '\n'

            return table_header + '\n' + table_rows

        def generate_md(searches, stars, lives, musics, brands, template_name):
            def search(item):
                word = item['word']
                url = f'https://www.douyin.com/search/{urllib.parse.quote(word)}'
                return f'1. [{word}]({url})'

            def star(item):
                name = item['user_info']['nickname']
                uid = item['user_info']['uid']
                suid = item['user_info']['sec_uid']
                url = f'https://www.iesdouyin.com/share/user/{uid}?sec_uid={suid}'
                return f'1. [{name}]({url})'

            def live(item):
                uid = item['user']['id']
                suid = item['user']['sec_uid']
                nickname = item['user']['nickname']
                title = item['room']['title']
                roomid = item['room']['id']
                user_url = f'https://www.iesdouyin.com/share/user/{uid}?sec_uid={suid}'
                live_url = f'https://webcast.amemv.com/webcast/reflow/{roomid}'
                if not title:
                    title = '看直播'
                return f'1. [{title}]({live_url}) - [{nickname}]({user_url})'

            def music(item):
                info = item['music_info']
                title = info['title']
                author = info['author']
                if 'play_url' in info:
                    play_url = info['play_url']['uri']
                    return f'1. [{title}]({play_url}) - {author}'
                return f'1. {title} - {author}'

            searchMd = '暂无数据'
            if searches:
                searchMd = '\n'.join([search(item) for item in searches])

            starMd = '暂无数据'
            if stars:
                starMd = '\n'.join([star(item) for item in stars])

            liveMd = '暂无数据'
            if lives:
                liveMd = '\n'.join([live(item) for item in lives])

            musicMd = '暂无数据'
            if musics:
                musicMd = '\n'.join([music(item) for item in musics])

            brandsMd = '暂无数据'
            if brands:
                brandsMd = generate_brand_table_md(brands)

            template_file = os.path.join('templates', platform, template_name)
            with open(template_file, encoding='utf-8') as f:
                readme = f.read()

            readme = readme.replace("{updateTime}", current_time())
            readme = readme.replace("{searches}", searchMd)
            readme = readme.replace("{stars}", starMd)
            readme = readme.replace("{lives}", liveMd)
            readme = readme.replace("{musics}", musicMd)
            readme = readme.replace("{brands}", brandsMd)
            return readme

        def save_raw_response(resp: Response, filename: str):
            if resp:
                content = resp.text
                date = current_date()
                file = os.path.join('outputs', platform, 'raw', date, f'{filename}.json')
                write_text(file, content)

        def save_brand_raw_response(resp: Response, category: str):
            if resp:
                content = resp.text
                date = current_date()
                file = os.path.join('outputs', platform, 'raw', date, 'brand', f'{category}.json')
                write_text(file, content)

        dy = Douyin()
        
        # Get hot search
        searches, resp = dy.get_hot_search()
        save_raw_response(resp, 'hot-search')
        time.sleep(1)
        
        # Get hot stars
        stars, resp = dy.get_hot_star()
        save_raw_response(resp, 'hot-star')
        time.sleep(1)
        
        # Get hot lives
        lives, resp = dy.get_hot_live()
        save_raw_response(resp, 'hot-live')
        time.sleep(1)
        
        # Get hot music
        musics, resp = dy.get_hot_music()
        save_raw_response(resp, 'hot-music')
        time.sleep(1)
        
        # Get brands
        categories, resp = dy.get_brand_category()
        save_raw_response(resp, 'brand-category')
        time.sleep(1)

        brand_map = {}
        for category in categories:
            cname = category['name']
            cid = int(category['id'])
            brands, resp = dy.get_hot_brand(cid)
            save_brand_raw_response(resp, cname)
            brand_map[cname] = brands
            time.sleep(1)

        # Generate and save README
        readme = generate_md(searches, stars, lives, musics, brand_map, 'README.md')
        readme_file = os.path.join('outputs', platform, 'README.md')
        write_text(readme_file, readme)

        # Generate and save archive
        archive_md = generate_md(searches, stars, lives, musics, brand_map, 'archive.md')
        archive_file = os.path.join('outputs', platform, 'archives', f'{current_date()}.md')
        write_text(archive_file, archive_md)

        logger.info(f'✓ {platform} task completed successfully')
    except Exception as e:
        logger.exception(f'✗ {platform} task failed: {e}')


# ==================== Main Entry Point ====================

def main():
    """Run all platform tasks"""
    logger.info('========================================')
    logger.info('Starting hot-hub unified tasks')
    logger.info('========================================')
    
    # Run all platforms
    run_github()
    run_toutiao()
    # run_weibo()
    run_zhihu()
    run_douyin()
    
    logger.info('========================================')
    logger.info('All tasks completed')
    logger.info('========================================')


if __name__ == "__main__":
    main()
