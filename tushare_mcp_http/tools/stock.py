"""
股票工具模块

该模块提供与 A 股股票相关的数据查询工具，包括：

行情数据：
- get_daily_quote: 日线行情
- get_weekly_quote: 周线行情
- get_monthly_quote: 月线行情
- get_daily_basic: 每日指标（PE、PB、市值等）
- get_adj_factor: 复权因子
- get_suspend_info: 停复牌信息

基础数据：
- get_stock_list: 股票基础列表
- get_trade_calendar: 交易日历

财务数据：
- get_income_statement: 利润表
- get_balance_sheet: 资产负债表
- get_cashflow_statement: 现金流量表
- get_financial_indicator: 财务指标
- get_forecast: 业绩预告
- get_express: 业绩快报
- get_dividend: 分红送股

股东数据：
- get_top10_holders: 前十大股东
- get_top10_floatholders: 前十大流通股东
- get_share_number: 股东人数

融资融券：
- get_margin_detail: 融资融券交易明细

通用查询：
- tushare_query: 通用 Tushare API 查询接口
"""

try:
    from .base import format_response, format_error
except ImportError:
    from base import format_response, format_error


def register_stock_tools(mcp, pro):
    """
    注册股票相关工具到 MCP 服务器
    
    Args:
        mcp: FastMCP 服务器实例
        pro: Tushare Pro API 实例
    """
    @mcp.tool()
    def tushare_query(api_name: str, params: dict = None, fields: str = None) -> dict:
        """
        通用Tushare数据查询工具
        
        Args:
            api_name: Tushare接口名称，如 'daily', 'stock_basic' 等
            params: 查询参数字典，如 {'ts_code': '000001.SZ', 'start_date': '20240101'}
            fields: 返回字段，如 'ts_code,trade_date,close'，默认返回全部字段
        
        Returns:
            dict: 包含查询结果或错误信息
        """
        try:
            if params is None:
                params = {}
            df = pro.query(api_name, **params, fields=fields)
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_stock_list(exchange: str = '', list_status: str = 'L', 
                       market: str = '', is_hs: str = '') -> dict:
        """
        获取股票基础列表
        
        Args:
            exchange: 交易所 SSE上交所 SZSE深交所 BSE北交所
            list_status: 上市状态 L上市 D退市 P暂停上市
            market: 市场类别 主板/创业板/科创板/CDR/北交所
            is_hs: 是否沪深港通标的 N否 H沪股通 S深股通
        
        Returns:
            dict: 股票列表数据
        """
        try:
            df = pro.stock_basic(
                exchange=exchange, 
                list_status=list_status,
                market=market,
                is_hs=is_hs
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_trade_calendar(exchange: str = 'SSE', start_date: str = '', 
                          end_date: str = '', is_open: str = '') -> dict:
        """
        获取交易日历
        
        Args:
            exchange: 交易所 SSE上交所 SZSE深交所 CFFEX中金所 SHFE上期所 CZCE郑商所 DCE大商所 INE上能源
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
            is_open: 是否交易 0休市 1交易
        
        Returns:
            dict: 交易日历数据
        """
        try:
            df = pro.trade_cal(
                exchange=exchange,
                start_date=start_date,
                end_date=end_date,
                is_open=is_open
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_daily_quote(ts_code: str = '', trade_date: str = '', 
                        start_date: str = '', end_date: str = '') -> dict:
        """
        获取股票日线行情数据
        
        Args:
            ts_code: 股票代码，支持多个股票同时提取，逗号分隔
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 日线行情数据
        """
        try:
            df = pro.daily(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_weekly_quote(ts_code: str = '', start_date: str = '', 
                         end_date: str = '') -> dict:
        """
        获取股票周线行情数据
        
        Args:
            ts_code: 股票代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 周线行情数据
        """
        try:
            df = pro.weekly(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_monthly_quote(ts_code: str = '', start_date: str = '', 
                          end_date: str = '') -> dict:
        """
        获取股票月线行情数据
        
        Args:
            ts_code: 股票代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 月线行情数据
        """
        try:
            df = pro.monthly(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_daily_basic(ts_code: str = '', trade_date: str = '', 
                        start_date: str = '', end_date: str = '') -> dict:
        """
        获取每日指标数据（PE、PB、市值等）
        
        Args:
            ts_code: 股票代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 每日指标数据
        """
        try:
            df = pro.daily_basic(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_adj_factor(ts_code: str = '', start_date: str = '', 
                       end_date: str = '') -> dict:
        """
        获取股票复权因子
        
        Args:
            ts_code: 股票代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 复权因子数据
        """
        try:
            df = pro.adj_factor(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_suspend_info(ts_code: str = '', trade_date: str = '', 
                         start_date: str = '', end_date: str = '') -> dict:
        """
        获取股票停复牌信息
        
        Args:
            ts_code: 股票代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 停复牌信息
        """
        try:
            df = pro.suspend_d(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_income_statement(ts_code: str, start_date: str = '', 
                             end_date: str = '', period: str = '', 
                             report_type: str = '1') -> dict:
        """
        获取利润表数据
        
        Args:
            ts_code: 股票代码（必填）
            start_date: 公告开始日期 YYYYMMDD
            end_date: 公告结束日期 YYYYMMDD
            period: 报告期 YYYYMMDD
            report_type: 报告类型 1合并报表 2单季合并
        
        Returns:
            dict: 利润表数据
        """
        try:
            df = pro.income(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date,
                period=period,
                report_type=report_type
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_balance_sheet(ts_code: str, start_date: str = '', 
                          end_date: str = '', period: str = '', 
                          report_type: str = '1') -> dict:
        """
        获取资产负债表数据
        
        Args:
            ts_code: 股票代码（必填）
            start_date: 公告开始日期 YYYYMMDD
            end_date: 公告结束日期 YYYYMMDD
            period: 报告期 YYYYMMDD
            report_type: 报告类型 1合并报表 2单季合并
        
        Returns:
            dict: 资产负债表数据
        """
        try:
            df = pro.balancesheet(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date,
                period=period,
                report_type=report_type
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_cashflow_statement(ts_code: str, start_date: str = '', 
                               end_date: str = '', period: str = '', 
                               report_type: str = '1') -> dict:
        """
        获取现金流量表数据
        
        Args:
            ts_code: 股票代码（必填）
            start_date: 公告开始日期 YYYYMMDD
            end_date: 公告结束日期 YYYYMMDD
            period: 报告期 YYYYMMDD
            report_type: 报告类型 1合并报表 2单季合并
        
        Returns:
            dict: 现金流量表数据
        """
        try:
            df = pro.cashflow(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date,
                period=period,
                report_type=report_type
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_financial_indicator(ts_code: str, start_date: str = '', 
                                end_date: str = '', period: str = '') -> dict:
        """
        获取财务指标数据
        
        Args:
            ts_code: 股票代码（必填）
            start_date: 公告开始日期 YYYYMMDD
            end_date: 公告结束日期 YYYYMMDD
            period: 报告期 YYYYMMDD
        
        Returns:
            dict: 财务指标数据
        """
        try:
            df = pro.fina_indicator(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date,
                period=period
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_forecast(ts_code: str = '', period: str = '', 
                     start_date: str = '', end_date: str = '') -> dict:
        """
        获取业绩预告数据
        
        Args:
            ts_code: 股票代码
            period: 报告期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 业绩预告数据
        """
        try:
            df = pro.forecast(
                ts_code=ts_code,
                period=period,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_express(ts_code: str = '', period: str = '', 
                    start_date: str = '', end_date: str = '') -> dict:
        """
        获取业绩快报数据
        
        Args:
            ts_code: 股票代码
            period: 报告期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 业绩快报数据
        """
        try:
            df = pro.express(
                ts_code=ts_code,
                period=period,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_dividend(ts_code: str = '', ann_date: str = '', 
                     start_date: str = '', end_date: str = '') -> dict:
        """
        获取分红送股数据
        
        Args:
            ts_code: 股票代码
            ann_date: 公告日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 分红送股数据
        """
        try:
            df = pro.dividend(
                ts_code=ts_code,
                ann_date=ann_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_top10_holders(ts_code: str, period: str = '', 
                          start_date: str = '', end_date: str = '') -> dict:
        """
        获取前十大股东数据
        
        Args:
            ts_code: 股票代码
            period: 报告期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 前十大股东数据
        """
        try:
            df = pro.top10_holders(
                ts_code=ts_code,
                period=period,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_top10_floatholders(ts_code: str, period: str = '', 
                               start_date: str = '', end_date: str = '') -> dict:
        """
        获取前十大流通股东数据
        
        Args:
            ts_code: 股票代码
            period: 报告期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 前十大流通股东数据
        """
        try:
            df = pro.top10_floatholders(
                ts_code=ts_code,
                period=period,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_share_number(ts_code: str, start_date: str = '', 
                         end_date: str = '') -> dict:
        """
        获取股东人数数据
        
        Args:
            ts_code: 股票代码
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 股东人数数据
        """
        try:
            df = pro.stk_holdernumber(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_margin_detail(ts_code: str = '', trade_date: str = '', 
                          start_date: str = '', end_date: str = '') -> dict:
        """
        获取融资融券交易明细
        
        Args:
            ts_code: 股票代码
            trade_date: 交易日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: 融资融券交易明细
        """
        try:
            df = pro.margin_detail(
                ts_code=ts_code,
                trade_date=trade_date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)
