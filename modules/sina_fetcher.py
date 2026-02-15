"""
新浪财经数据获取模块
"""
import requests
import logging
from typing import Dict, List, Any
from config import API_CONFIG, HEADERS

logger = logging.getLogger(__name__)


def fetch_sina_news() -> Dict[str, Any]:
    """
    获取新浪财经新闻
    
    Returns:
        Dict: 包含新闻列表或错误信息的字典
    """
    config = API_CONFIG['sina']
    
    try:
        logger.info("正在请求新浪财经 API...")
        
        response = requests.get(
            config['url'],
            params=config['params'],
            headers=HEADERS,
            timeout=config['timeout']
        )
        response.raise_for_status()
        
        data = response.json()
        news_list = []
        
        if 'result' in data and 'data' in data['result']:
            items = data['result']['data']
            for item in items:
                news_list.append({
                    'title': item.get('title', '').strip(),
                    'time': item.get('ctime', ''),
                    'url': item.get('url', ''),
                    'source': '新浪财经'
                })
            logger.info(f"成功获取 {len(news_list)} 条新浪财经新闻")
        else:
            logger.warning("新浪财经 API 返回数据格式异常")
        
        return {
            'status': 'success',
            'source': '新浪财经',
            'count': len(news_list),
            'data': news_list
        }
        
    except requests.RequestException as e:
        logger.error(f"新浪财经请求失败: {str(e)}")
        return {'error': f'请求失败: {str(e)}'}
    except Exception as e:
        logger.error(f"新浪财经处理异常: {str(e)}")
        return {'error': f'处理异常: {str(e)}'}
