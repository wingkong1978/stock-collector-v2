"""
报告生成模块
"""
import logging
from datetime import datetime
from typing import Dict, List, Any

logger = logging.getLogger(__name__)


class ReportGenerator:
    """报告生成器"""
    
    def __init__(self):
        self.lines = []
        
    def add_header(self) -> None:
        """添加报告头部"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.lines.extend([
            "📊 股票财经新闻采集报告",
            f"⏰ 采集时间: {timestamp}",
            "=" * 50,
            ""
        ])
        
    def add_market_section(self, market_data: Dict[str, Any]) -> None:
        """添加市场指数部分"""
        self.lines.extend([
            "📈 【市场主要指数】",
            "-" * 30
        ])
        
        if market_data.get('status') == 'success':
            for idx in market_data['data']:
                try:
                    change_pct = float(idx.get('change_pct', 0))
                    emoji = "📈" if change_pct >= 0 else "📉"
                    self.lines.append(
                        f"{emoji} {idx['name']}: {idx['current']} ({change_pct:+.2f}%)"
                    )
                except (ValueError, TypeError):
                    self.lines.append(f"📊 {idx['name']}: {idx.get('current', '--')}")
        else:
            self.lines.append("⚠️ 市场数据获取失败")
            
        self.lines.append("")
        
    def add_hot_news_section(self, hot_news: Dict[str, Any]) -> None:
        """添加财经热榜部分"""
        self.lines.extend([
            "🔥 【今日头条财经热榜】",
            "-" * 30
        ])
        
        if hot_news.get('status') == 'success':
            for i, news in enumerate(hot_news['data'][:8], 1):
                hot_value = news.get('hot_value', '')
                hot_str = self._format_hot_value(hot_value)
                self.lines.append(f"{i}. {news['title']} {hot_str}")
        else:
            self.lines.append(f"⚠️ 财经热榜获取失败: {hot_news.get('error', '')}")
            
        self.lines.append("")
        
    def add_news_section(self, news_data: Dict[str, Any]) -> None:
        """添加财经新闻部分"""
        self.lines.extend([
            "📰 【最新财经新闻】",
            "-" * 30
        ])
        
        if news_data.get('status') == 'success':
            for i, news in enumerate(news_data['data'][:8], 1):
                self.lines.append(f"{i}. {news['title']}")
                time_str = self._format_time(news.get('time', ''))
                if time_str:
                    self.lines.append(f"   ⏱️ {time_str} | 来源: {news.get('source', '')}")
        else:
            self.lines.append(f"⚠️ 财经新闻获取失败: {news_data.get('error', '')}")
            
        self.lines.append("")
        
    def add_custom_section(self, title: str, data: Dict[str, Any]) -> None:
        """添加自定义部分"""
        icon = self._get_section_icon(title)
        self.lines.extend([
            f"{icon} 【{title}】",
            "-" * 30
        ])
        
        if data.get('status') == 'success':
            for i, news in enumerate(data['data'][:5], 1):
                self.lines.append(f"{i}. {news['title']}")
                time_str = self._format_time(news.get('time', ''))
                if time_str:
                    self.lines.append(f"   ⏱️ {time_str}")
        else:
            self.lines.append(f"⚠️ {title}获取失败")
            
        self.lines.append("")
        
    def _get_section_icon(self, title: str) -> str:
        """获取部分图标"""
        icons = {
            '东方财富': '💹',
            '腾讯财经': '🐧',
            '腾讯股市热点': '🔥',
            '华尔街见闻': '🌐',
            '华尔街见闻快讯': '⚡',
            '财联社': '📢',
            '财联社电报': '📡'
        }
        return icons.get(title, '📄')
        
    def add_footer(self) -> None:
        """添加报告尾部"""
        self.lines.extend([
            "=" * 50,
            "💡 数据源: 新浪/头条/东方财富/腾讯/华尔街见闻/财联社",
            "⚠️ 投资有风险，入市需谨慎"
        ])
        
    def generate(self) -> str:
        """生成完整报告"""
        return "\n".join(self.lines)
        
    @staticmethod
    def _format_hot_value(hot_value: str) -> str:
        """格式化热度值"""
        if not hot_value:
            return ""
        try:
            hv = int(hot_value)
            if hv >= 10000:
                return f"🔥{hv//10000}万"
            else:
                return f"🔥{hv}"
        except (ValueError, TypeError):
            return ""
            
    @staticmethod
    def _format_time(time_str) -> str:
        """格式化时间戳"""
        if not time_str:
            return ""
        try:
            # 转换为字符串
            time_str = str(time_str)
            # 尝试解析时间戳
            if time_str.isdigit():
                dt = datetime.fromtimestamp(int(time_str))
                return dt.strftime("%m-%d %H:%M")
            elif len(time_str) > 10:
                return time_str[5:16]
            return time_str
        except (ValueError, TypeError):
            return str(time_str)
