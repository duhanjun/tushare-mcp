"""
债券工具模块

该模块提供与债券相关的数据查询工具：
- get_cb_basic: 获取可转债基础信息
- get_cb_daily: 获取可转债日线行情
- get_cb_issue: 获取可转债发行信息
"""

try:
    from .base import format_response, format_error
except ImportError:
    from base import format_response, format_error


def register_bond_tools(mcp, pro):
    """
    注册债券相关工具到 MCP 服务器
    
    Args:
        mcp: FastMCP 服务器实例
        pro: Tushare Pro API 实例
    """
    @mcp.tool()
    def get_cb_basic(ts_code: str = '', name: str = '') -> dict:
        """
        获取可转债基础信息
        
        Args:
            ts_code: 可转债代码
            name: 可转债名称
        
        Returns:
            dict: 可转债基础信息
        """
        try:
            df = pro.cb_basic(ts_code=ts_code, name=name)
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_cb_daily(ts_code: str = '', trade_date: str = '', 
                     start_date: str = '', end_date: str = '') -> dict:
        """
        获取可转债日线行情数据
        
        Args:
            ts_code: 可转债代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 可转债日线行情数据
        """
        try:
            df = pro.cb_daily(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_cb_issue(ts_code: str = '') -> dict:
        """
        获取可转债发行信息
        
        Args:
            ts_code: 可转债代码
        
        Returns:
            dict: 可转债发行信息
        """
        try:
            df = pro.cb_issue(ts_code=ts_code)
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_cb_price_chg(ts_code: str = '', start_date: str = '', 
                         end_date: str = '') -> dict:
        """
        获取可转债价格变动数据
        
        Args:
            ts_code: 可转债代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 可转债价格变动数据
        """
        try:
            df = pro.cb_price_chg(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_cb_share(ts_code: str = '', start_date: str = '', 
                     end_date: str = '') -> dict:
        """
        获取可转债转股数据
        
        Args:
            ts_code: 可转债代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 可转债转股数据
        """
        try:
            df = pro.cb_share(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_bond_basic(ts_code: str = '', name: str = '') -> dict:
        """
        获取债券基础信息
        
        Args:
            ts_code: 债券代码
            name: 债券名称
        
        Returns:
            dict: 债券基础信息
        """
        try:
            df = pro.bond_basic(ts_code=ts_code, name=name)
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_bond_daily(ts_code: str = '', trade_date: str = '', 
                       start_date: str = '', end_date: str = '') -> dict:
        """
        获取债券日线行情数据
        
        Args:
            ts_code: 债券代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 债券日线行情数据
        """
        try:
            df = pro.bond_daily(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)
