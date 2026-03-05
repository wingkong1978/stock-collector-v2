"""
图表生成模块 - 生成财经新闻数据可视化图表
默认语言：中文
"""
import matplotlib
matplotlib.use('Agg')  # 无头模式
import matplotlib.pyplot as plt
from matplotlib import font_manager
import os
from datetime import datetime
from typing import Dict, List, Any

# 设置中文字体
FONT_PATH = '/usr/share/fonts/google-noto-cjk/NotoSansCJK-Regular.ttc'
if os.path.exists(FONT_PATH):
    font_manager.fontManager.addfont(FONT_PATH)
    CHINESE_FONT = font_manager.FontProperties(fname=FONT_PATH)
else:
    CHINESE_FONT = None

plt.rcParams['font.family'] = 'Noto Sans CJK JP' if CHINESE_FONT else 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False


class ChartGenerator:
    """图表生成器 - 默认中文"""
    
    def __init__(self, output_dir: str = None):
        if output_dir is None:
            output_dir = os.path.join(os.path.dirname(__file__), '..', 'charts')
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
    def _get_font(self, size=10):
        """获取中文字体"""
        if CHINESE_FONT:
            return CHINESE_FONT
        return None
        
    def generate_all_charts(self, all_news_data: Dict[str, Any]) -> str:
        """
        生成所有图表
        
        Returns:
            生成的图表文件路径
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_path = os.path.join(self.output_dir, f'finance_charts_{timestamp}.png')
        
        # 创建图表
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        self._fig = fig
        fig.suptitle('财经新闻数据分析', fontsize=16, fontweight='bold', 
                     fontproperties=self._get_font(16))
        
        # 1. 数据源分布饼图
        self._plot_source_distribution(axes[0, 0], all_news_data)
        
        # 2. 热门话题柱状图
        self._plot_hot_topics(axes[0, 1], all_news_data)
        
        # 3. 今日头条热榜
        self._plot_toutiao_hot(axes[1, 0], all_news_data)
        
        # 4. 市场板块关注度雷达图
        self._plot_sector_attention(axes[1, 1], all_news_data)
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=150, bbox_inches='tight', 
                    facecolor='white', edgecolor='none')
        plt.close()
        
        return output_path
    
    def _plot_source_distribution(self, ax, all_news_data: Dict[str, Any]):
        """绘制数据源分布饼图"""
        sources = {}
        source_names = {
            'toutiao': '今日头条',
            'sina': '新浪财经',
            'eastmoney': '东方财富',
            'qq': '腾讯财经',
            'qq_hot': '腾讯热点',
            'wallstreet': '华尔街见闻',
            'wallstreet_fast': '华尔街快讯',
            'cailianshe': '财联社'
        }
        
        for key, data in all_news_data.items():
            if data.get('status') == 'success':
                name = source_names.get(key, key)
                sources[name] = len(data.get('data', []))
        
        if sources:
            colors = plt.cm.Set3(range(len(sources)))
            wedges, texts, autotexts = ax.pie(
                sources.values(), 
                labels=sources.keys(), 
                autopct='%1.1f%%',
                colors=colors, 
                startangle=90,
                textprops={'fontproperties': self._get_font(9)}
            )
            for text in texts:
                text.set_fontproperties(self._get_font(9))
        
        ax.set_title('数据来源分布', fontsize=12, fontweight='bold', 
                     fontproperties=self._get_font(12))
    
    def _plot_hot_topics(self, ax, all_news_data: Dict[str, Any]):
        """绘制热门话题柱状图"""
        # 统计关键词
        keywords = {}
        keyword_patterns = {
            '两会/政策': ['两会', '政府', '政策', '报告', '人大'],
            '中东/油价': ['伊朗', '中东', '油价', '石油', '霍尔木兹'],
            '科技股': ['科技', '芯片', '半导体', 'AI', '人工智能', '英伟达'],
            '房地产': ['楼市', '房地产', '房价', '地产'],
            '新能源': ['新能源', '电动车', '光伏', '储能'],
            '金融/银行': ['银行', '金融', '证券', '保险'],
            '黄金/贵金属': ['黄金', '贵金属', '白银'],
            '医药': ['医药', '药', '医疗', '健康']
        }
        
        all_text = []
        for data in all_news_data.values():
            if data.get('status') == 'success':
                for news in data.get('data', []):
                    all_text.append(news.get('title', ''))
        
        all_text = ' '.join(all_text)
        
        for topic, patterns in keyword_patterns.items():
            count = sum(1 for p in patterns if p in all_text)
            if count > 0:
                keywords[topic] = count
        
        if keywords:
            keywords = dict(sorted(keywords.items(), key=lambda x: x[1], reverse=True))
            y_pos = range(len(keywords))
            bars = ax.barh(y_pos, list(keywords.values()), 
                          color=plt.cm.viridis(range(len(keywords))))
            ax.set_yticks(y_pos)
            ax.set_yticklabels(list(keywords.keys()), 
                              fontproperties=self._get_font(10))
            ax.set_xlabel('新闻数量', fontproperties=self._get_font(10))
            ax.invert_yaxis()
            
            for i, v in enumerate(keywords.values()):
                ax.text(v + 0.3, i, str(v), va='center', 
                       fontproperties=self._get_font(9))
        
        ax.set_title('热门话题统计', fontsize=12, fontweight='bold',
                     fontproperties=self._get_font(12))
    
    def _plot_toutiao_hot(self, ax, all_news_data: Dict[str, Any]):
        """绘制今日头条热榜"""
        toutiao_data = all_news_data.get('toutiao', {})
        
        if toutiao_data.get('status') == 'success':
            news_list = toutiao_data.get('data', [])[:6]  # 取前6条
            
            titles = []
            values = []
            
            for news in news_list:
                title = news.get('title', '')[:10] + '...' if len(news.get('title', '')) > 10 else news.get('title', '')
                hot_value = news.get('hot_value', '0')
                try:
                    hot_num = int(hot_value)
                    if hot_num >= 10000:
                        hot_num = hot_num // 10000
                    titles.append(title)
                    values.append(hot_num)
                except:
                    continue
            
            if titles and values:
                bars = ax.bar(range(len(titles)), values, 
                             color=plt.cm.Reds([0.9, 0.8, 0.7, 0.6, 0.5, 0.4][:len(titles)]))
                ax.set_xticks(range(len(titles)))
                ax.set_xticklabels(titles, rotation=30, ha='right', fontsize=8,
                                  fontproperties=self._get_font(8))
                ax.set_ylabel('热度 (万)', fontproperties=self._get_font(10))
                
                for i, v in enumerate(values):
                    ax.text(i, v + max(values)*0.02, f'{v}万', ha='center', 
                           fontsize=8, fontproperties=self._get_font(8))
        
        ax.set_title('今日头条财经热榜', fontsize=12, fontweight='bold',
                     fontproperties=self._get_font(12))
    
    def _plot_sector_attention(self, ax, all_news_data: Dict[str, Any]):
        """绘制市场板块关注度雷达图"""
        all_text = []
        for data in all_news_data.values():
            if data.get('status') == 'success':
                for news in data.get('data', []):
                    all_text.append(news.get('title', ''))
        
        all_text = ' '.join(all_text)
        
        # 统计各板块提及次数
        sectors = {
            '科技股': ['科技', '芯片', '半导体', 'AI', '人工智能'],
            '新能源': ['新能源', '电动车', '光伏', '储能', '电池'],
            '银行': ['银行', '金融'],
            '医药': ['医药', '药', '医疗'],
            '地产': ['楼市', '房地产', '地产', '房价']
        }
        
        attention = []
        labels = []
        
        for sector, keywords in sectors.items():
            count = sum(all_text.count(kw) for kw in keywords)
            attention.append(min(count * 10, 100))  # 转换为百分比
            labels.append(sector)
        
        # 如果没有数据，显示提示
        if sum(attention) == 0:
            ax.text(0.5, 0.5, '暂无数据', ha='center', va='center', 
                   fontsize=14, fontproperties=self._get_font(14))
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
            ax.set_title('市场板块关注度', fontsize=12, fontweight='bold',
                        fontproperties=self._get_font(12))
            return
        
        # 转换为极坐标
        angles = [n / float(len(labels)) * 2 * 3.14159 for n in range(len(labels))]
        attention += attention[:1]
        angles += angles[:1]
        
        # 清除当前ax并创建极坐标子图
        position = ax.get_position()
        ax.remove()
        ax_polar = self._fig.add_subplot(2, 2, 4, projection='polar')
        
        ax_polar.plot(angles, attention, 'o-', linewidth=2, color='#2196F3')
        ax_polar.fill(angles, attention, alpha=0.25, color='#2196F3')
        ax_polar.set_xticks(angles[:-1])
        ax_polar.set_xticklabels(labels, fontproperties=self._get_font(10))
        ax_polar.set_ylim(0, 100)
        
        ax_polar.set_title('市场板块关注度', fontsize=12, fontweight='bold', pad=20,
                          fontproperties=self._get_font(12))


def generate_charts(all_news_data: Dict[str, Any], output_dir: str = None) -> str:
    """
    生成图表的便捷函数
    
    Args:
        all_news_data: 所有新闻数据
        output_dir: 输出目录
        
    Returns:
        生成的图表文件路径
    """
    generator = ChartGenerator(output_dir)
    return generator.generate_all_charts(all_news_data)


if __name__ == '__main__':
    # 测试
    test_data = {
        'toutiao': {'status': 'success', 'data': [
            {'title': '测试新闻1', 'hot_value': '1000000'},
            {'title': '测试新闻2', 'hot_value': '500000'}
        ]},
        'sina': {'status': 'success', 'data': [
            {'title': '两会报告发布'},
            {'title': '科技股大涨'}
        ]}
    }
    
    path = generate_charts(test_data)
    print(f'测试图表已生成: {path}')
