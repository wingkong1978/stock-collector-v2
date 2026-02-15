"""
Stock Collector - 股票财经新闻采集模块主程序
"""
import sys
import os
import logging
from datetime import datetime

# 添加模块路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import REPORTS_DIR, LOGS_DIR, LOG_CONFIG
from modules.sina_fetcher import fetch_sina_news
from modules.toutiao_fetcher import fetch_toutiao_finance
from modules.market_fetcher import fetch_market_data
from modules.report_generator import ReportGenerator


def setup_logging():
    """配置日志"""
    logging.basicConfig(
        level=getattr(logging, LOG_CONFIG['level']),
        format=LOG_CONFIG['format'],
        handlers=[
            logging.FileHandler(LOG_CONFIG['file'], encoding='utf-8'),
            logging.StreamHandler(sys.stdout)
        ]
    )
    return logging.getLogger(__name__)


def main():
    """主程序入口"""
    logger = setup_logging()
    
    logger.info("=" * 50)
    logger.info("启动 Stock Collector 股票财经新闻采集模块")
    logger.info("=" * 50)
    
    print("🚀 启动 Stock Collector 股票财经新闻采集模块...")
    print("📡 正在连接各大财经数据源...")
    print()
    
    # 创建报告生成器
    generator = ReportGenerator()
    generator.add_header()
    
    # 1. 获取市场指数
    logger.info("开始获取市场指数数据...")
    market_data = fetch_market_data()
    generator.add_market_section(market_data)
    
    # 2. 获取财经热榜
    logger.info("开始获取今日头条财经热榜...")
    hot_news = fetch_toutiao_finance()
    generator.add_hot_news_section(hot_news)
    
    # 3. 获取财经新闻
    logger.info("开始获取新浪财经新闻...")
    news_data = fetch_sina_news()
    generator.add_news_section(news_data)
    
    # 4. 生成报告
    generator.add_footer()
    report = generator.generate()
    
    # 输出报告
    print(report)
    
    # 保存报告
    filename = os.path.join(
        REPORTS_DIR,
        f"stock_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    )
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(report)
    
    logger.info(f"报告已保存至: {filename}")
    print(f"\n💾 报告已保存至: {filename}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
