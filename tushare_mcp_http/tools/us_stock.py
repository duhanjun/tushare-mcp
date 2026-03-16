"""
美股工具模块

该模块提供与美股相关的数据查询工具：
- get_us_basic: 获取美股基础信息
- get_us_daily: 获取美股日线行情
"""

try:
    from .base import format_response, format_error
except ImportError:
    from base import format_response, format_error


def register_us_stock_tools(mcp, pro):
    """
    注册美股相关工具到 MCP 服务器
    
    Args:
        mcp: FastMCP 服务器实例
        pro: Tushare Pro API 实例
    """
    @mcp.tool()
    def get_us_basic(ts_code: str = '', name: str = '', 
                     list_status: str = '') -> dict:
        """
        获取美股基础信息
        
        Args:
            ts_code: 美股代码
            name: 美股名称
            list_status: 上市状态 L上市 D退市 P暂停
        
        Returns:
            dict: 美股基础信息
        """
        try:
            df = pro.us_basic(
                ts_code=ts_code,
                name=name,
                list_status=list_status
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_us_daily(ts_code: str = '', trade_date: str = '', 
                     start_date: str = '', end_date: str = '') -> dict:
        """
        获取美股日线行情数据
        
        Args:
            ts_code: 美股代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 美股日线行情数据
        """
        try:
            df = pro.us_daily(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_us_adj(ts_code: str = '', start_date: str = '', 
                   end_date: str = '') -> dict:
        """
        获取美股复权因子数据
        
        Args:
            ts_code: 美股代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 美股复权因子数据
        """
        try:
            df = pro.us_adj(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_us_income(ts_code: str, period: str = '', 
                      start_date: str = '', end_date: str = '') -> dict:
        """
        获取美股利润表数据
        
        Args:
            ts_code: 美股代码（必填）
            period: 报告期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 美股利润表数据
        """
        try:
            df = pro.us_income(
                ts_code=ts_code,
                period=period,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_us_balancesheet(ts_code: str, period: str = '', 
                            start_date: str = '', end_date: str = '') -> dict:
        """
        获取美股资产负债表数据
        
        Args:
            ts_code: 美股代码（必填）
            period: 报告期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 美股资产负债表数据
        """
        try:
            df = pro.us_balancesheet(
                ts_code=ts_code,
                period=period,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_us_cashflow(ts_code: str, period: str = '', 
                        start_date: str = '', end_date: str = '') -> dict:
        """
        获取美股现金流量表数据
        
        Args:
            ts_code: 美股代码（必填）
            period: 报告期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 美股现金流量表数据
        """
        try:
            df = pro.us_cashflow(
                ts_code=ts_code,
                period=period,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)
