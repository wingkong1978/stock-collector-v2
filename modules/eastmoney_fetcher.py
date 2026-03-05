"""
东方财富数据获取模块 - 使用公告API
"""
import requests
import logging
from typing import Dict, List, Any
from config import HEADERS

logger = logging.getLogger(__name__)


def fetch_eastmoney_news() -> Dict[str, Any]:
    """
    获取东方财富公告新闻
    
    Returns:
        Dict: 包含新闻列表或错误信息的字典
    """
    url = "https://np-anotice-stock.eastmoney.com/api/security/ann"
    
    try:
        logger.info("正在请求东方财富 API...")
        
        params = {
            "page_size": 20,
            "page_index": 1
        }
        
        response = requests.get(
            url,
            params=params,
            headers=HEADERS,
            timeout=15
        )
        response.raise_for_status()
        
        data = response.json()
        news_list = []
        
        if data.get("success") == 1 and "data" in data:
            items = data["data"].get("list", [])
            for item in items:
                title = item.get("title", "").strip()
                if title:
                    # 提取股票名称
                    codes = item.get("codes", [])
                    stock_name = ""
                    if codes:
                        stock_name = codes[0].get("short_name", "")
                    
                    news_list.append({
                        'title': f"{stock_name}: {title}" if stock_name else title,
                        'time': item.get("display_time", ""),
                        'source': '东方财富'
                    })
        
        logger.info(f"成功获取 {len(news_list)} 条东方财富公告")
        
        return {
            'status': 'success',
            'source': '东方财富',
            'count': len(news_list),
            'data': news_list[:10]  # 只返回前10条
        }
        
    except requests.RequestException as e:
        logger.error(f"东方财富请求失败: {str(e)}")
        return {'error': f'请求失败: {str(e)}'}
    except Exception as e:
        logger.error(f"东方财富处理异常: {str(e)}")
        return {'error': f'处理异常: {str(e)}'}
