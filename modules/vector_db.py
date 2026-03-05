#!/usr/bin/env python3
"""
Vector Database Module for Stock Collector
使用 ChromaDB 内置 embedding 功能
"""

import chromadb
import json
import os
from datetime import datetime
from typing import List, Dict, Any

class NewsVectorDB:
    """新闻向量数据库管理类"""
    
    def __init__(self, db_path: str = None, collection_name: str = "finance_news"):
        """初始化向量数据库"""
        if db_path is None:
            db_path = os.path.expanduser("~/.openclaw/workspace/stock-collector/data/vector_db")
        
        self.db_path = db_path
        os.makedirs(db_path, exist_ok=True)
        
        # 初始化 ChromaDB 客户端
        self.client = chromadb.PersistentClient(path=db_path)
        
        # 使用 ChromaDB 内置的 embedding 函数
        self.embedding_func = None
        try:
            from chromadb.utils import embedding_functions
            self.embedding_func = embedding_functions.DefaultEmbeddingFunction()
        except:
            pass
        
        # 获取或创建集合
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            embedding_function=self.embedding_func,
            metadata={"description": "财经新闻向量数据库"}
        )
        
        print("✓ 向量数据库初始化完成")
    
    def add_news_batch(self, news_list: List[Dict[str, Any]]) -> List[str]:
        """批量添加新闻"""
        ids = []
        documents = []
        metadatas = []
        
        for i, news in enumerate(news_list):
            news_id = f"news_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{i}"
            
            title = news.get("title", "")
            content = news.get("content", "")
            
            metadata = {
                "title": title,
                "source": news.get("source", "未知"),
                "publish_time": news.get("publish_time", datetime.now().isoformat()),
                "added_time": datetime.now().isoformat()
            }
            
            ids.append(news_id)
            documents.append(content)
            metadatas.append(metadata)
        
        # 批量添加 (embedding 自动生成)
        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )
        
        return ids
    
    def search_similar(self, query: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """语义搜索相似新闻"""
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        news_list = []
        if results["ids"] and len(results["ids"][0]) > 0:
            for i in range(len(results["ids"][0])):
                news_list.append({
                    "id": results["ids"][0][i],
                    "title": results["metadatas"][0][i].get("title", ""),
                    "content": results["documents"][0][i],
                    "source": results["metadatas"][0][i].get("source", ""),
                    "publish_time": results["metadatas"][0][i].get("publish_time", ""),
                    "distance": results["distances"][0][i] if "distances" in results else None
                })
        
        return news_list
    
    def get_all_news(self, limit: int = 100) -> List[Dict[str, Any]]:
        """获取所有新闻"""
        results = self.collection.get(limit=limit)
        
        news_list = []
        if results["ids"]:
            for i in range(len(results["ids"])):
                news_list.append({
                    "id": results["ids"][i],
                    "title": results["metadatas"][i].get("title", ""),
                    "content": results["documents"][i],
                    "source": results["metadatas"][i].get("source", ""),
                    "publish_time": results["metadatas"][i].get("publish_time", "")
                })
        
        return news_list
    
    def get_stats(self) -> Dict[str, Any]:
        """获取数据库统计信息"""
        return {
            "total_news": self.collection.count(),
            "db_path": self.db_path,
            "collection_name": self.collection.name
        }


def import_today_news():
    """导入今天采集的新闻到向量数据库"""
    print("=" * 60)
    print("📊 财经新闻向量化存储")
    print("=" * 60)
    
    db = NewsVectorDB()
    
    # 今天的新闻数据
    news_list = [
        {
            "title": "香港开始对超级豪宅加税",
            "content": "香港开始对超级豪宅加税，引发市场广泛关注。这是香港特区政府调控房地产市场的重要举措。",
            "source": "今日头条财经热榜",
            "publish_time": "2026-03-04"
        },
        {
            "title": "金饰价格一夜跌50元",
            "content": "金饰价格一夜之间下跌50元，投资者关注黄金市场波动。黄金价格受国际形势影响出现回调。",
            "source": "今日头条财经热榜",
            "publish_time": "2026-03-04"
        },
        {
            "title": "老铺黄金涨价底气在哪",
            "content": "分析老铺黄金涨价的背后原因和市场底气。品牌溢价、工艺价值和稀缺性成为主要支撑因素。",
            "source": "今日头条财经热榜",
            "publish_time": "2026-03-04"
        },
        {
            "title": "三桶油同时紧急提醒短期波动",
            "content": "中石油、中石化、中海油同时紧急提醒市场关注短期油价波动风险，建议投资者谨慎操作。",
            "source": "今日头条财经热榜",
            "publish_time": "2026-03-04"
        },
        {
            "title": "中金：北上楼市拐点渐行渐近",
            "content": "中金公司发布报告表示，北上楼市拐点渐行渐近，市场有望迎来新一轮调整周期。",
            "source": "今日头条财经热榜",
            "publish_time": "2026-03-04"
        },
        {
            "title": "迪拜空运停摆，全球20%黄金流动量冻结",
            "content": "迪拜空运停摆导致全球20%黄金流动量被冻结，市场波动可能加剧。中东局势紧张影响全球供应链。",
            "source": "新浪财经",
            "publish_time": "2026-03-04 13:50"
        },
        {
            "title": "过去2年香港迎209家新上市公司",
            "content": "过去2年香港迎来209家新上市公司，中金、中信证券及华泰国际合计保荐参与率超72%。",
            "source": "新浪财经",
            "publish_time": "2026-03-04 13:44"
        },
        {
            "title": "泰国基准股指下跌8%触发市场暂停交易",
            "content": "泰国基准股指大幅下跌8%，触发熔断机制，市场暂停交易。东南亚金融市场波动加剧。",
            "source": "新浪财经",
            "publish_time": "2026-03-04 13:29"
        },
        {
            "title": "摩根大通：霍尔木兹海峡关闭影响原油供应",
            "content": "摩根大通警告，若霍尔木兹海峡持续关闭，伊拉克和科威特原油供应可能在数日内中断。",
            "source": "新浪财经",
            "publish_time": "2026-03-04 13:28"
        },
        {
            "title": "马云最新发声",
            "content": "马云最新公开发声，引发市场和媒体广泛关注。阿里巴巴创始人就当前经济形势发表看法。",
            "source": "新浪财经",
            "publish_time": "2026-03-04 13:22"
        },
        {
            "title": "LG电子连续13年蝉联全球OLED电视市占率第一",
            "content": "LG电子宣布连续13年蝉联全球OLED电视市场市占率第一。",
            "source": "新浪财经",
            "publish_time": "2026-03-04 13:19"
        },
        {
            "title": "世界黄金协会：1月央行购金骤降八成",
            "content": "世界黄金协会报告显示，1月全球央行购金量骤降八成，但新玩家入场暗示更大趋势。",
            "source": "新浪财经",
            "publish_time": "2026-03-04 13:19"
        },
        {
            "title": "大会发言人：中方高度关注伊朗局势",
            "content": "大会发言人表示，中方高度关注当前伊朗局势发展。",
            "source": "新浪财经",
            "publish_time": "2026-03-04 13:17"
        }
    ]
    
    print(f"\n准备导入 {len(news_list)} 条新闻...")
    ids = db.add_news_batch(news_list)
    print(f"✓ 成功导入 {len(ids)} 条新闻")
    
    # 统计信息
    stats = db.get_stats()
    print(f"\n📊 数据库统计:")
    print(f"  - 总新闻数: {stats['total_news']}")
    print(f"  - 存储路径: {stats['db_path']}")
    
    # 测试语义搜索
    print(f"\n🔍 测试语义搜索:")
    queries = ["黄金价格", "股市波动", "石油供应", "房地产政策"]
    for query in queries:
        print(f"\n  查询: '{query}'")
        results = db.search_similar(query, n_results=2)
        for i, news in enumerate(results, 1):
            similarity = (1 - news['distance']) * 100 if news['distance'] else 0
            print(f"    {i}. {news['title']}")
            print(f"       来源: {news['source']} | 相似度: {similarity:.1f}%")
    
    print("\n" + "=" * 60)
    print("✅ 新闻向量化存储完成！")
    print("=" * 60)
    return db


if __name__ == "__main__":
    import_today_news()
