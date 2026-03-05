"""
Stock Collector - 股票财经新闻采集模块主程序 (扩展版)
支持多数据源：新浪财经、今日头条、东方财富、腾讯财经、华尔街见闻、财联社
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
from modules.eastmoney_fetcher import fetch_eastmoney_news
from modules.qq_fetcher import fetch_qq_finance, fetch_qq_stock_hot
from modules.wallstreetcn_fetcher import fetch_wallstreetcn_news, fetch_wallstreetcn_fast
from modules.cailianshe_fetcher import fetch_cailianshe_news, fetch_cailianshe_telegram
from modules.report_generator import ReportGenerator
from save_to_vectordb import save_news_to_vectordb
from modules.chart_generator import generate_charts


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
    
    logger.info("=" * 60)
    logger.info("启动 Stock Collector 股票财经新闻采集模块")
    logger.info("支持数据源: 新浪/头条/东方财富/腾讯/华尔街见闻/财联社")
    logger.info("=" * 60)
    
    print("🚀 启动 Stock Collector 股票财经新闻采集模块...")
    print("📡 正在连接各大财经数据源...")
    print("   ✓ 新浪财经")
    print("   ✓ 今日头条")
    print("   ✓ 东方财富")
    print("   ✓ 腾讯财经")
    print("   ✓ 华尔街见闻")
    print("   ✓ 财联社")
    print()
    
    # 存储所有数据用于向量数据库
    all_news_data = {}
    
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
    all_news_data['toutiao'] = hot_news
    
    # 3. 获取主要财经新闻（新浪财经）
    logger.info("开始获取新浪财经新闻...")
    news_data = fetch_sina_news()
    generator.add_news_section(news_data)
    all_news_data['sina'] = news_data
    
    # 4. 获取东方财富新闻
    logger.info("开始获取东方财富新闻...")
    eastmoney_data = fetch_eastmoney_news()
    generator.add_custom_section("东方财富要闻", eastmoney_data)
    all_news_data['eastmoney'] = eastmoney_data
    
    # 5. 获取腾讯财经新闻
    logger.info("开始获取腾讯财经新闻...")
    qq_data = fetch_qq_finance()
    qq_hot = fetch_qq_stock_hot()
    generator.add_custom_section("腾讯财经", qq_data)
    generator.add_custom_section("腾讯股市热点", qq_hot)
    all_news_data['qq'] = qq_data
    all_news_data['qq_hot'] = qq_hot
    
    # 6. 获取华尔街见闻
    logger.info("开始获取华尔街见闻新闻...")
    wallstreet_data = fetch_wallstreetcn_news()
    wallstreet_fast = fetch_wallstreetcn_fast()
    generator.add_custom_section("华尔街见闻", wallstreet_data)
    generator.add_custom_section("华尔街见闻快讯", wallstreet_fast)
    all_news_data['wallstreet'] = wallstreet_data
    all_news_data['wallstreet_fast'] = wallstreet_fast
    
    # 7. 获取财联社电报
    logger.info("开始获取财联社电报...")
    cailianshe_tg = fetch_cailianshe_telegram()
    generator.add_custom_section("财联社电报", cailianshe_tg)
    all_news_data['cailianshe'] = cailianshe_tg
    
    # 8. 生成报告
    generator.add_footer()
    report = generator.generate()
    
    # 输出报告
    print(report)
    
    # 9. 保存到向量数据库
    logger.info("开始保存到向量数据库...")
    print("\n🗄️ 正在保存新闻到向量数据库...")
    try:
        saved_count = save_news_to_vectordb(all_news_data)
        logger.info(f"成功保存 {saved_count} 条新闻到向量数据库")
        print(f"✅ 成功保存 {saved_count} 条新闻到向量数据库")
    except Exception as e:
        logger.error(f"保存到向量数据库失败: {e}")
        print(f"❌ 保存到向量数据库失败: {e}")
    
    # 保存报告
    filename = os.path.join(
        REPORTS_DIR,
        f"stock_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    )
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(report)
    
    logger.info(f"报告已保存至: {filename}")
    print(f"\n💾 报告已保存至: {filename}")
    
    # 10. 生成数据可视化图表
    logger.info("开始生成数据可视化图表...")
    print("\n📊 正在生成数据可视化图表...")
    try:
        chart_path = generate_charts(all_news_data)
        logger.info(f"图表已保存至: {chart_path}")
        print(f"✅ 图表已保存至: {chart_path}")
    except Exception as e:
        logger.error(f"生成图表失败: {e}")
        print(f"⚠️  生成图表失败: {e}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
