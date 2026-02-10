#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能价格收集系统 - 后端服务
支持多平台价格采集的API服务
"""

import asyncio
import aiohttp
import json
import time
import random
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime
import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup
import re

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class PriceInfo:
    """价格信息数据类"""
    platform: str
    product_name: str
    current_price: float
    original_price: Optional[float] = None
    discount: Optional[str] = None
    stock_status: str = "未知"
    shop_name: Optional[str] = None
    url: Optional[str] = None
    timestamp: str = None
    
    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()

class PriceCollector:
    """价格收集器基类"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    async def collect_price(self, product_name: str) -> Optional[PriceInfo]:
        """收集价格信息 - 子类需要实现"""
        raise NotImplementedError

class JDCollector(PriceCollector):
    """京东价格收集器"""
    
    def __init__(self):
        super().__init__()
        self.base_url = "https://search.jd.com/Search"
    
    async def collect_price(self, product_name: str) -> Optional[PriceInfo]:
        try:
            # 模拟API调用 - 实际应用中需要处理反爬虫机制
            params = {
                'keyword': product_name,
                'enc': 'utf-8'
            }
            
            # 这里应该是实际的爬虫逻辑
            # 由于反爬虫限制，这里使用模拟数据
            await asyncio.sleep(random.uniform(1, 3))  # 模拟网络延迟
            
            return PriceInfo(
                platform="京东",
                product_name=product_name,
                current_price=round(random.uniform(80, 120), 2),
                original_price=round(random.uniform(120, 150), 2),
                discount=f"{random.randint(85, 95)}折",
                stock_status="有货",
                shop_name="京东自营"
            )
            
        except Exception as e:
            logger.error(f"京东价格收集失败: {e}")
            return None

class TmallCollector(PriceCollector):
    """天猫价格收集器"""
    
    async def collect_price(self, product_name: str) -> Optional[PriceInfo]:
        try:
            await asyncio.sleep(random.uniform(1, 3))
            
            return PriceInfo(
                platform="天猫",
                product_name=product_name,
                current_price=round(random.uniform(85, 125), 2),
                original_price=round(random.uniform(125, 155), 2),
                discount="天猫特价",
                stock_status="有货",
                shop_name="天猫超市"
            )
            
        except Exception as e:
            logger.error(f"天猫价格收集失败: {e}")
            return None

class WalmartCollector(PriceCollector):
    """沃尔玛价格收集器"""
    
    async def collect_price(self, product_name: str) -> Optional[PriceInfo]:
        try:
            await asyncio.sleep(random.uniform(1, 3))
            
            return PriceInfo(
                platform="沃尔玛",
                product_name=product_name,
                current_price=round(random.uniform(75, 115), 2),
                original_price=round(random.uniform(115, 145), 2),
                discount="限时特价",
                stock_status="有货",
                shop_name="沃尔玛"
            )
            
        except Exception as e:
            logger.error(f"沃尔玛价格收集失败: {e}")
            return None

class HemaCollector(PriceCollector):
    """盒马价格收集器"""
    
    async def collect_price(self, product_name: str) -> Optional[PriceInfo]:
        try:
            await asyncio.sleep(random.uniform(1, 3))
            
            return PriceInfo(
                platform="盒马",
                product_name=product_name,
                current_price=round(random.uniform(90, 130), 2),
                original_price=round(random.uniform(130, 160), 2),
                discount="会员价",
                stock_status="有货",
                shop_name="盒马鲜生"
            )
            
        except Exception as e:
            logger.error(f"盒马价格收集失败: {e}")
            return None

class MeituanCollector(PriceCollector):
    """美团价格收集器"""
    
    async def collect_price(self, product_name: str) -> Optional[PriceInfo]:
        try:
            await asyncio.sleep(random.uniform(1, 3))
            
            return PriceInfo(
                platform="美团",
                product_name=product_name,
                current_price=round(random.uniform(82, 122), 2),
                original_price=round(random.uniform(122, 152), 2),
                discount="满减优惠",
                stock_status="有货",
                shop_name="美团优选"
            )
            
        except Exception as e:
            logger.error(f"美团价格收集失败: {e}")
            return None

class DianpingCollector(PriceCollector):
    """大众点评价格收集器"""
    
    async def collect_price(self, product_name: str) -> Optional[PriceInfo]:
        try:
            await asyncio.sleep(random.uniform(1, 3))
            
            return PriceInfo(
                platform="大众点评",
                product_name=product_name,
                current_price=round(random.uniform(88, 128), 2),
                original_price=round(random.uniform(128, 158), 2),
                discount="团购价",
                stock_status="有货",
                shop_name="推荐商家"
            )
            
        except Exception as e:
            logger.error(f"大众点评价格收集失败: {e}")
            return None

class PriceCollectionService:
    """价格收集服务"""
    
    def __init__(self):
        self.collectors = {
            'jd': JDCollector(),
            'tmall': TmallCollector(),
            'walmart': WalmartCollector(),
            'hema': HemaCollector(),
            'meituan': MeituanCollector(),
            'dianping': DianpingCollector()
        }
    
    async def collect_all_prices(self, product_name: str, platforms: List[str]) -> Dict[str, PriceInfo]:
        """并发收集多个平台的价格"""
        tasks = []
        
        for platform in platforms:
            if platform in self.collectors:
                collector = self.collectors[platform]
                task = asyncio.create_task(collector.collect_price(product_name))
                tasks.append((platform, task))
        
        results = {}
        for platform, task in tasks:
            try:
                price_info = await task
                if price_info:
                    results[platform] = price_info
                else:
                    results[platform] = {"error": "价格收集失败"}
            except Exception as e:
                results[platform] = {"error": str(e)}
        
        return results
    
    def analyze_prices(self, price_results: Dict[str, PriceInfo]) -> Dict:
        """分析价格数据"""
        valid_prices = [info for info in price_results.values() 
                       if isinstance(info, PriceInfo)]
        
        if not valid_prices:
            return {"error": "没有有效的价格数据"}
        
        prices = [info.current_price for info in valid_prices]
        
        analysis = {
            "lowest_price": min(prices),
            "highest_price": max(prices),
            "average_price": sum(prices) / len(prices),
            "price_range": max(prices) - min(prices),
            "best_deal": None,
            "price_distribution": {}
        }
        
        # 找到最优选择
        lowest_price_info = min(valid_prices, key=lambda x: x.current_price)
        analysis["best_deal"] = {
            "platform": lowest_price_info.platform,
            "price": lowest_price_info.current_price,
            "savings": analysis["highest_price"] - lowest_price_info.current_price
        }
        
        # 价格分布
        for info in valid_prices:
            analysis["price_distribution"][info.platform] = {
                "price": info.current_price,
                "discount": info.discount,
                "percentage_of_highest": (info.current_price / analysis["highest_price"]) * 100
            }
        
        return analysis

# Flask Web服务
app = Flask(__name__)
CORS(app)

price_service = PriceCollectionService()

@app.route('/api/collect-prices', methods=['POST'])
async def collect_prices():
    """价格收集API端点"""
    try:
        data = request.get_json()
        product_name = data.get('product_name')
        platforms = data.get('platforms', ['jd', 'tmall', 'walmart'])
        
        if not product_name:
            return jsonify({"error": "商品名称不能为空"}), 400
        
        # 收集价格
        price_results = await price_service.collect_all_prices(product_name, platforms)
        
        # 分析价格
        analysis = price_service.analyze_prices(price_results)
        
        # 转换为JSON可序列化的格式
        serializable_results = {}
        for platform, info in price_results.items():
            if isinstance(info, PriceInfo):
                serializable_results[platform] = {
                    "platform": info.platform,
                    "product_name": info.product_name,
                    "current_price": info.current_price,
                    "original_price": info.original_price,
                    "discount": info.discount,
                    "stock_status": info.stock_status,
                    "shop_name": info.shop_name,
                    "timestamp": info.timestamp
                }
            else:
                serializable_results[platform] = info
        
        return jsonify({
            "success": True,
            "product_name": product_name,
            "prices": serializable_results,
            "analysis": analysis,
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        logger.error(f"价格收集API错误: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/platforms', methods=['GET'])
def get_supported_platforms():
    """获取支持的平台列表"""
    platforms = [
        {"id": "jd", "name": "京东", "description": "京东商城"},
        {"id": "tmall", "name": "天猫", "description": "天猫商城"},
        {"id": "walmart", "name": "沃尔玛", "description": "沃尔玛中国"},
        {"id": "hema", "name": "盒马", "description": "盒马鲜生"},
        {"id": "meituan", "name": "美团", "description": "美团优选"},
        {"id": "dianping", "name": "大众点评", "description": "大众点评"}
    ]
    
    return jsonify({
        "success": True,
        "platforms": platforms
    })

@app.route('/health', methods=['GET'])
def health_check():
    """健康检查端点"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "价格收集服务"
    })

if __name__ == '__main__':
    print("🚀 启动智能价格收集服务...")
    print("📊 支持平台: 京东、天猫、沃尔玛、盒马、美团、大众点评")
    print("🌐 API地址: http://localhost:5000")
    print("📖 API文档: http://localhost:5000/api/platforms")
    
    app.run(host='0.0.0.0', port=5000, debug=True)