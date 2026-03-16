"""
指数工具模块

该模块提供与指数相关的数据查询工具：
- get_index_basic: 获取指数基础信息
- get_index_daily: 获取指数日线行情
- get_index_weekly: 获取指数周线行情
- get_index_monthly: 获取指数月线行情
- get_index_weight: 获取指数成分股权重
- get_index_dailybasic: 获取指数每日指标
- get_index_classify: 获取指数分类
"""

try:
    from .base import format_response, format_error
except ImportError:
    from base import format_response, format_error


def register_index_tools(mcp, pro):
    """
    注册指数相关工具到 MCP 服务器
    
    Args:
        mcp: FastMCP 服务器实例
        pro: Tushare Pro API 实例
    """
    @mcp.tool()
    def get_index_basic(market: str = '', publisher: str = '', 
                        name: str = '') -> dict:
        """
        获取指数基础信息
        
        Args:
            market: 市场 SSE上交所 SZSE深交所 CICC中金所
            publisher: 发布商
            name: 指数名称
        
        Returns:
            dict: 指数基础信息
        """
        try:
            df = pro.index_basic(
                market=market,
                publisher=publisher,
                name=name
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_index_daily(ts_code: str = '', trade_date: str = '', 
                        start_date: str = '', end_date: str = '') -> dict:
        """
        获取指数日线行情数据
        
        Args:
            ts_code: 指数代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 指数日线行情数据
        """
        try:
            df = pro.index_daily(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_index_weekly(ts_code: str = '', start_date: str = '', 
                         end_date: str = '') -> dict:
        """
        获取指数周线行情数据
        
        Args:
            ts_code: 指数代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 指数周线行情数据
        """
        try:
            df = pro.index_weekly(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_index_monthly(ts_code: str = '', start_date: str = '', 
                          end_date: str = '') -> dict:
        """
        获取指数月线行情数据
        
        Args:
            ts_code: 指数代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 指数月线行情数据
        """
        try:
            df = pro.index_monthly(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_index_weight(index_code: str, start_date: str = '', 
                         end_date: str = '') -> dict:
        """
        获取指数成分股权重
        
        Args:
            index_code: 指数代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 指数成分股权重数据
        """
        try:
            df = pro.index_weight(
                index_code=index_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_index_dailybasic(ts_code: str = '', trade_date: str = '', 
                             start_date: str = '', end_date: str = '') -> dict:
        """
        获取指数每日指标数据
        
        Args:
            ts_code: 指数代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 指数每日指标数据
        """
        try:
            df = pro.index_dailybasic(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_index_classify(src: str = 'SSE') -> dict:
        """
        获取指数分类
        
        Args:
            src: 来源 SSE上交所 SZSE深交所
        
        Returns:
            dict: 指数分类数据
        """
        try:
            df = pro.index_classify(src=src)
            return format_response(df)
        except Exception as e:
            return format_error(e)
