"""
工具模块初始化文件

该模块作为工具模块的入口点，导出所有子模块的工具注册函数。
通过 register_all_tools 函数，可以一次性注册所有数据类型的工具。

支持的工具模块：
- stock: 股票相关数据工具
- index: 指数相关数据工具
- fund: 基金相关数据工具
- futures: 期货相关数据工具
- bond: 债券相关数据工具
- hk_stock: 港股相关数据工具
- us_stock: 美股相关数据工具
- macro: 宏观经济数据工具
- common: 通用工具（API列表、文档查询、连接测试）
"""

try:
    from .base import format_response, format_error, TushareBase
    from .stock import register_stock_tools
    from .index import register_index_tools
    from .fund import register_fund_tools
    from .futures import register_futures_tools
    from .bond import register_bond_tools
    from .hk_stock import register_hk_stock_tools
    from .us_stock import register_us_stock_tools
    from .macro import register_macro_tools
    from .common import register_common_tools
except ImportError:
    from base import format_response, format_error, TushareBase
    from stock import register_stock_tools
    from index import register_index_tools
    from fund import register_fund_tools
    from futures import register_futures_tools
    from bond import register_bond_tools
    from hk_stock import register_hk_stock_tools
    from us_stock import register_us_stock_tools
    from macro import register_macro_tools
    from common import register_common_tools


def register_all_tools(mcp, pro):
    """
    注册所有工具到 MCP 服务器
    
    该函数依次调用各个数据类型的注册函数，
    将所有 Tushare 数据接口注册为 MCP 工具。
    
    Args:
        mcp: FastMCP 服务器实例
        pro: Tushare Pro API 实例
    """
    # 注册通用工具（API列表查询、文档查询、连接测试）
    register_common_tools(mcp, pro)
    # 注册股票相关工具
    register_stock_tools(mcp, pro)
    # 注册指数相关工具
    register_index_tools(mcp, pro)
    # 注册基金相关工具
    register_fund_tools(mcp, pro)
    # 注册期货相关工具
    register_futures_tools(mcp, pro)
    # 注册债券相关工具
    register_bond_tools(mcp, pro)
    # 注册港股相关工具
    register_hk_stock_tools(mcp, pro)
    # 注册美股相关工具
    register_us_stock_tools(mcp, pro)
    # 注册宏观经济相关工具
    register_macro_tools(mcp, pro)
