"""
基金工具模块

该模块提供与基金相关的数据查询工具：
- get_fund_basic: 获取基金基础信息
- get_fund_nav: 获取基金净值数据
- get_fund_daily: 获取场内基金日线行情
- get_fund_adj: 获取基金复权数据
- get_fund_div: 获取基金分红数据
- get_fund_portfolio: 获取基金持仓数据
- get_fund_manager: 获取基金经理信息
- get_fund_company: 获取基金公司信息
- get_fund_share: 获取基金份额数据
"""

try:
    from .base import format_response, format_error
except ImportError:
    from base import format_response, format_error


def register_fund_tools(mcp, pro):
    """
    注册基金相关工具到 MCP 服务器
    
    Args:
        mcp: FastMCP 服务器实例
        pro: Tushare Pro API 实例
    """
    @mcp.tool()
    def get_fund_basic(market: str = '', fund_type: str = '', 
                       name: str = '') -> dict:
        """
        获取基金基础信息
        
        Args:
            market: 交易市场 E场内 O场外
            fund_type: 基金类型
            name: 基金名称
        
        Returns:
            dict: 基金基础信息
        """
        try:
            df = pro.fund_basic(
                market=market,
                fund_type=fund_type,
                name=name
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fund_nav(ts_code: str = '', start_date: str = '', 
                     end_date: str = '') -> dict:
        """
        获取基金净值数据
        
        Args:
            ts_code: 基金代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 基金净值数据
        """
        try:
            df = pro.fund_nav(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fund_daily(ts_code: str = '', trade_date: str = '', 
                       start_date: str = '', end_date: str = '') -> dict:
        """
        获取场内基金日线行情
        
        Args:
            ts_code: 基金代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 场内基金日线行情数据
        """
        try:
            df = pro.fund_daily(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fund_adj(ts_code: str = '', start_date: str = '', 
                     end_date: str = '') -> dict:
        """
        获取基金复权数据
        
        Args:
            ts_code: 基金代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 基金复权数据
        """
        try:
            df = pro.fund_adj(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fund_div(ts_code: str = '', start_date: str = '', 
                     end_date: str = '') -> dict:
        """
        获取基金分红数据
        
        Args:
            ts_code: 基金代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 基金分红数据
        """
        try:
            df = pro.fund_div(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fund_portfolio(ts_code: str, period: str = '', 
                           start_date: str = '', end_date: str = '') -> dict:
        """
        获取基金持仓数据
        
        Args:
            ts_code: 基金代码（必填）
            period: 报告期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 基金持仓数据
        """
        try:
            df = pro.fund_portfolio(
                ts_code=ts_code,
                period=period,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fund_manager(ts_code: str = '') -> dict:
        """
        获取基金经理信息
        
        Args:
            ts_code: 基金代码
        
        Returns:
            dict: 基金经理信息
        """
        try:
            df = pro.fund_manager(ts_code=ts_code)
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fund_company() -> dict:
        """
        获取基金公司信息
        
        Returns:
            dict: 基金公司信息
        """
        try:
            df = pro.fund_company()
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fund_share(ts_code: str = '', start_date: str = '', 
                       end_date: str = '') -> dict:
        """
        获取基金份额数据
        
        Args:
            ts_code: 基金代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 基金份额数据
        """
        try:
            df = pro.fund_share(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)
