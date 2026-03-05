"""
将股票财经新闻保存到向量数据库
"""
import json
import os
from datetime import datetime

DB_PATH = '/root/.openclaw/workspace/vector_db.json'

def text_to_vector(text, dim=128):
    """文本向量化"""
    vector = [0.0] * dim
    normalized_text = text.lower()
    
    for i in range(len(normalized_text) - 1):
        bigram = normalized_text[i:i+2]
        hash_val = 0
        for char in bigram:
            hash_val = ((hash_val << 5) - hash_val) + ord(char)
            hash_val = hash_val & hash_val
        index = abs(hash_val) % dim
        vector[index] += 1
    
    # 归一化
    magnitude = sum(v ** 2 for v in vector) ** 0.5
    if magnitude > 0:
        vector = [v / magnitude for v in vector]
    return vector

def save_news_to_vectordb(all_news_data):
    """保存新闻到向量数据库"""
    # 加载数据库
    db = {'collections': {}}
    if os.path.exists(DB_PATH):
        with open(DB_PATH, 'r', encoding='utf-8') as f:
            db = json.load(f)
    
    # 创建或获取 stock-news 集合
    if 'stock-news' not in db['collections']:
        db['collections']['stock-news'] = {
            'name': 'stock-news',
            'documents': [],
            'created_at': datetime.now().isoformat()
        }
    
    collection = db['collections']['stock-news']
    saved_count = 0
    
    # 处理每个数据源的新闻
    for source, data in all_news_data.items():
        if data.get('status') != 'success':
            continue
            
        for news in data.get('data', []):
            # 构建文档内容
            content = f"{news.get('title', '')}"
            if 'summary' in news:
                content += f" {news['summary']}"
            
            # 创建文档
            doc = {
                'id': f"stock-{source}-{datetime.now().strftime('%Y%m%d')}-{saved_count}",
                'title': news.get('title', ''),
                'source': source,
                'content': content[:1000],  # 限制长度
                'vector': text_to_vector(content),
                'timestamp': datetime.now().isoformat(),
                'metadata': {
                    'original_time': news.get('time', ''),
                    'hot_value': news.get('hot_value', ''),
                    'url': news.get('url', '')
                }
            }
            
            collection['documents'].append(doc)
            saved_count += 1
    
    # 保存数据库
    collection['updated_at'] = datetime.now().isoformat()
    with open(DB_PATH, 'w', encoding='utf-8') as f:
        json.dump(db, f, ensure_ascii=False, indent=2)
    
    return saved_count

if __name__ == '__main__':
    # 测试
    test_data = {
        'sina': {'status': 'success', 'data': [{'title': '测试新闻', 'time': '2026-03-05'}]}
    }
    count = save_news_to_vectordb(test_data)
    print(f"保存了 {count} 条新闻")
