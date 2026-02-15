"""
市场指数数据获取模块
"""
import requests
import logging
from typing import Dict, List, Any
from config import API_CONFIG, HEADERS

logger = logging.getLogger(__name__)


def fetch_market_data() -> Dict[str, Any]:
    """
    获取市场主要指数数据
    
    Returns:
        Dict: 包含指数数据或错误信息的字典
    """
    config = API_CONFIG['market']
    results = []
    
    logger.info("正在请求市场指数数据...")
    
    for idx in config['indices']:
        url = f"{config['base_url']}={idx['code']}"
        try:
            resp = requests.get(
                url, 
                headers=HEADERS, 
                timeout=config['timeout']
            )
            resp.raise_for_status()
            
            content = resp.text
            if len(content) > 20:
                # 解析返回数据: var hq_str_s_sh000001="上证指数,3260.45,12.34,0.38";
                start = content.find('"') + 1
                end = content.find('"', start)
                if start > 0 and end > start:
                    data_str = content[start:end]
                    parts = data_str.split(',')
                    if len(parts) >= 3:
                        results.append({
                            'name': parts[0] or idx['name'],
                            'current': parts[1],
                            'change': parts[2],
                            'change_pct': parts[3] if len(parts) > 3 else '0'
                        })
                        
        except requests.RequestException as e:
            logger.warning(f"获取 {idx['name']} 数据失败: {str(e)}")
            continue
        except Exception as e:
            logger.warning(f"解析 {idx['name']} 数据异常: {str(e)}")
            continue
    
    if results:
        logger.info(f"成功获取 {len(results)} 个市场指数")
        return {
            'status': 'success',
            'count': len(results),
            'data': results
        }
    else:
        logger.error("所有市场指数获取失败")
        return {'error': '所有市场指数获取失败'}
