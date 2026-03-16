"""
期货工具模块

该模块提供与期货相关的数据查询工具：
- get_fut_basic: 获取期货合约基础信息
- get_fut_daily: 获取期货日线行情
- get_fut_mins: 获取期货分钟行情
- get_fut_holding: 获取期货持仓数据
- get_fut_settle: 获取期货结算参数
- get_fut_mapping: 获取主力与连续合约映射
- get_fut_wsr: 获取仓单日报数据
- get_index_fut_daily: 获取股指期货日线行情
"""

try:
    from .base import format_response, format_error
except ImportError:
    from base import format_response, format_error


def register_futures_tools(mcp, pro):
    """
    注册期货相关工具到 MCP 服务器
    
    Args:
        mcp: FastMCP 服务器实例
        pro: Tushare Pro API 实例
    """
    @mcp.tool()
    def get_fut_basic(exchange: str = '', fut_type: str = '', 
                      fut_code: str = '') -> dict:
        """
        获取期货合约基础信息
        
        Args:
            exchange: 交易所 CFFEX中金所 DCE大商所 CZCE郑商所 SHFE上期所 INE上能源
            fut_type: 合约类型
            fut_code: 合约代码
        
        Returns:
            dict: 期货合约基础信息
        """
        try:
            df = pro.fut_basic(
                exchange=exchange,
                fut_type=fut_type,
                fut_code=fut_code
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fut_daily(ts_code: str = '', trade_date: str = '', 
                      start_date: str = '', end_date: str = '', 
                      exchange: str = '') -> dict:
        """
        获取期货日线行情数据
        
        Args:
            ts_code: 合约代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
            exchange: 交易所
        
        Returns:
            dict: 期货日线行情数据
        """
        try:
            df = pro.fut_daily(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date,
                exchange=exchange
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fut_mins(ts_code: str, freq: str = '1min', 
                     start_date: str = '', end_date: str = '') -> dict:
        """
        获取期货分钟行情数据
        
        Args:
            ts_code: 合约代码（必填）
            freq: 分钟频率 1min/5min/15min/30min/60min
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 期货分钟行情数据
        """
        try:
            df = pro.fut_mins(
                ts_code=ts_code,
                freq=freq,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fut_holding(ts_code: str = '', trade_date: str = '', 
                        start_date: str = '', end_date: str = '') -> dict:
        """
        获取期货持仓数据
        
        Args:
            ts_code: 合约代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 期货持仓数据
        """
        try:
            df = pro.fut_holding(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fut_settle(ts_code: str = '', trade_date: str = '', 
                       start_date: str = '', end_date: str = '', 
                       exchange: str = '') -> dict:
        """
        获取期货结算参数数据
        
        Args:
            ts_code: 合约代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
            exchange: 交易所
        
        Returns:
            dict: 期货结算参数数据
        """
        try:
            df = pro.fut_settle(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date,
                exchange=exchange
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fut_mapping(ts_code: str = '', trade_date: str = '', 
                        start_date: str = '', end_date: str = '') -> dict:
        """
        获取期货主力与连续合约映射数据
        
        Args:
            ts_code: 合约代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 期货主力与连续合约映射数据
        """
        try:
            df = pro.fut_mapping(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_fut_wsr(ts_code: str = '', trade_date: str = '', 
                    start_date: str = '', end_date: str = '') -> dict:
        """
        获取仓单日报数据
        
        Args:
            ts_code: 合约代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 仓单日报数据
        """
        try:
            df = pro.fut_wsr(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_index_fut_daily(ts_code: str = '', trade_date: str = '', 
                            start_date: str = '', end_date: str = '') -> dict:
        """
        获取股指期货日线行情数据
        
        Args:
            ts_code: 合约代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 股指期货日线行情数据
        """
        try:
            df = pro.index_fut_daily(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)
