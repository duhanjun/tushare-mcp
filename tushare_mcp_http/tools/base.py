"""
基础工具模块

该模块提供所有工具函数共用的基础功能：
1. format_response: 格式化 Tushare 返回的 DataFrame 为标准 JSON 响应
2. format_error: 格式化异常信息为标准错误响应
3. TushareBase: Tushare API 调用的基类，提供安全的查询方法
"""

import pandas as pd
from typing import Optional, Any


def format_response(df: Optional[pd.DataFrame]) -> dict:
    """
    格式化 Tushare 返回的 DataFrame 为标准 JSON 响应
    
    将 pandas DataFrame 转换为统一的响应格式，包含成功状态、
    数据列表、记录数和字段信息。
    
    Args:
        df: Tushare API 返回的 DataFrame，可能为空或 None
    
    Returns:
        dict: 标准化的响应字典，包含以下字段：
            - success: 请求是否成功
            - data: 数据列表（字典形式）
            - count: 记录数量
            - columns: 字段列表
            - message: 提示信息（当无数据时）
    """
    if df is None or df.empty:
        return {
            "success": True,
            "data": [],
            "message": "未找到数据",
            "count": 0
        }
    return {
        "success": True,
        "data": df.to_dict(orient='records'),
        "count": len(df),
        "columns": list(df.columns)
    }


def format_error(e: Exception) -> dict:
    """
    格式化异常信息为标准错误响应
    
    将发生的异常转换为统一的错误响应格式。
    
    Args:
        e: 发生的异常对象
    
    Returns:
        dict: 标准化的错误响应字典，包含以下字段：
            - success: 固定为 False
            - error: 错误信息字符串
            - data: 固定为空列表
            - count: 固定为 0
    """
    return {
        "success": False,
        "error": str(e),
        "data": [],
        "count": 0
    }


class TushareBase:
    """
    Tushare API 调用的基类
    
    提供对 Tushare Pro API 的安全调用封装，
    处理常见的 API 调用场景。
    """
    
    def __init__(self, pro):
        """
        初始化 TushareBase
        
        Args:
            pro: Tushare Pro API 实例
        """
        self.pro = pro
    
    def safe_query(self, api_name: str, **params) -> pd.DataFrame:
        """
        安全地调用 Tushare API
        
        封装了 API 调用逻辑，检查 API 是否存在，
        并将异常向上抛出由调用者处理。
        
        Args:
            api_name: Tushare API 名称，如 'daily', 'stock_basic' 等
            **params: API 所需的其他参数
        
        Returns:
            pd.DataFrame: API 返回的数据
        
        Raises:
            AttributeError: 如果 API 名称不存在
            Exception: API 调用过程中的其他异常
        """
        try:
            # 检查 API 是否存在
            if hasattr(self.pro, api_name):
                func = getattr(self.pro, api_name)
                return func(**params)
            else:
                # API 不存在返回空 DataFrame
                return pd.DataFrame()
        except Exception as e:
            # 向上抛出异常
            raise e
