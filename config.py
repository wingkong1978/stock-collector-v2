"""
Stock Collector - 股票财经新闻采集模块
配置文件
"""
import os

# 基础路径
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 子目录路径
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
LOGS_DIR = os.path.join(BASE_DIR, "logs")
MODULES_DIR = os.path.join(BASE_DIR, "modules")

# 确保目录存在
for dir_path in [REPORTS_DIR, LOGS_DIR]:
    os.makedirs(dir_path, exist_ok=True)

# API 配置
API_CONFIG = {
    'sina': {
        'url': 'https://feed.mix.sina.com.cn/api/roll/get',
        'params': {
            'pageid': 153,
            'lid': 2516,
            'num': 20,
            'versionNumber': '1.2.4',
            'encode': 'utf-8'
        },
        'timeout': 15
    },
    'toutiao': {
        'url': 'https://www.toutiao.com/hot-event/hot-board/',
        'params': {'origin': 'toutiao_pc'},
        'timeout': 15
    },
    'market': {
        'base_url': 'https://hq.sinajs.cn/list',
        'indices': [
            {'code': 's_sh000001', 'name': '上证指数'},
            {'code': 's_sz399001', 'name': '深证成指'},
            {'code': 's_sz399006', 'name': '创业板指'},
            {'code': 's_sh000300', 'name': '沪深300'},
            {'code': 's_sh000688', 'name': '科创50'},
        ],
        'timeout': 5
    }
}

# 请求头
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
}

# 日志配置
LOG_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'file': os.path.join(LOGS_DIR, 'stock_collector.log')
}
