"""
通用工具模块

该模块提供与 Tushare API 相关的通用工具函数：
1. get_api_list: 获取 Tushare 支持的 API 接口列表
2. get_api_doc: 获取指定 API 接口的详细文档
3. test_connection: 测试 Tushare API 连接状态

这些工具不直接访问具体数据，而是提供 API 元信息查询功能。
"""

try:
    from .base import format_response, format_error
except ImportError:
    from base import format_response, format_error


def register_common_tools(mcp, pro):
    """
    注册通用工具到 MCP 服务器
    
    Args:
        mcp: FastMCP 服务器实例
        pro: Tushare Pro API 实例
    """
    
    @mcp.tool()
    def get_api_list() -> dict:
        """
        获取 Tushare 支持的所有 API 接口列表
        
        返回 Tushare Pro 提供的所有可用 API 分类列表，
        包括股票、指数、基金、期货、债券、港股、美股和宏观经济数据等类别。
        
        Returns:
            dict: 包含 API 分类和接口列表的响应
        """
        api_list = [
            {"category": "股票基础数据", "apis": [
                {"name": "stock_basic", "desc": "股票列表"},
                {"name": "trade_cal", "desc": "交易日历"},
                {"name": "namechange", "desc": "股票曾用名"},
                {"name": "hs_const", "desc": "沪深港通成分股"}
            ]},
            {"category": "股票行情数据", "apis": [
                {"name": "daily", "desc": "日线行情"},
                {"name": "weekly", "desc": "周线行情"},
                {"name": "monthly", "desc": "月线行情"},
                {"name": "daily_basic", "desc": "每日指标"},
                {"name": "adj_factor", "desc": "复权因子"},
                {"name": "suspend_d", "desc": "停复牌"},
                {"name": "stk_limit", "desc": "涨跌停价格"}
            ]},
            {"category": "股票财务数据", "apis": [
                {"name": "income", "desc": "利润表"},
                {"name": "balancesheet", "desc": "资产负债表"},
                {"name": "cashflow", "desc": "现金流量表"},
                {"name": "fina_indicator", "desc": "财务指标"},
                {"name": "forecast", "desc": "业绩预告"},
                {"name": "express", "desc": "业绩快报"},
                {"name": "dividend", "desc": "分红送股"}
            ]},
            {"category": "指数数据", "apis": [
                {"name": "index_basic", "desc": "指数基础信息"},
                {"name": "index_daily", "desc": "指数日线行情"},
                {"name": "index_weekly", "desc": "指数周线行情"},
                {"name": "index_monthly", "desc": "指数月线行情"},
                {"name": "index_weight", "desc": "指数成分股权重"}
            ]},
            {"category": "基金数据", "apis": [
                {"name": "fund_basic", "desc": "基金基础信息"},
                {"name": "fund_nav", "desc": "基金净值"},
                {"name": "fund_daily", "desc": "场内基金行情"},
                {"name": "fund_div", "desc": "基金分红"},
                {"name": "fund_portfolio", "desc": "基金持仓"}
            ]},
            {"category": "期货数据", "apis": [
                {"name": "fut_basic", "desc": "期货合约基础信息"},
                {"name": "fut_daily", "desc": "期货日线行情"},
                {"name": "fut_mins", "desc": "期货分钟行情"},
                {"name": "fut_holding", "desc": "期货持仓"}
            ]},
            {"category": "债券数据", "apis": [
                {"name": "cb_basic", "desc": "可转债基础信息"},
                {"name": "cb_daily", "desc": "可转债日线行情"},
                {"name": "bond_basic", "desc": "债券基础信息"},
                {"name": "bond_daily", "desc": "债券日线行情"}
            ]},
            {"category": "港股数据", "apis": [
                {"name": "hk_basic", "desc": "港股基础信息"},
                {"name": "hk_daily", "desc": "港股日线行情"},
                {"name": "hk_hold", "desc": "港股通持股"}
            ]},
            {"category": "美股数据", "apis": [
                {"name": "us_basic", "desc": "美股基础信息"},
                {"name": "us_daily", "desc": "美股日线行情"}
            ]},
            {"category": "宏观数据", "apis": [
                {"name": "cn_cpi", "desc": "中国CPI"},
                {"name": "cn_ppi", "desc": "中国PPI"},
                {"name": "cn_gdp", "desc": "中国GDP"},
                {"name": "cn_pmi", "desc": "中国PMI"},
                {"name": "cn_m", "desc": "货币供应量"},
                {"name": "shibor", "desc": "Shibor利率"},
                {"name": "lpr", "desc": "LPR利率"}
            ]}
        ]
        return {
            "success": True,
            "data": api_list,
            "count": len(api_list)
        }

    @mcp.tool()
    def get_api_doc(api_name: str) -> dict:
        """
        获取指定 API 接口的文档说明
        
        根据 API 名称返回该接口的详细文档，包括：
        - 接口名称和描述
        - 输入参数说明
        - 返回字段列表
        
        Args:
            api_name: API 接口名称，如 'stock_basic', 'daily' 等
        
        Returns:
            dict: API 接口文档，如果 API 不存在则返回错误信息
        """
        api_docs = {
            "stock_basic": {
                "name": "股票列表",
                "desc": "获取沪深A股上市公司基础信息",
                "params": {
                    "exchange": {"type": "str", "desc": "交易所 SSE上交所 SZSE深交所 BSE北交所", "required": False},
                    "list_status": {"type": "str", "desc": "上市状态 L上市 D退市 P暂停", "required": False, "default": "L"},
                    "market": {"type": "str", "desc": "市场类别 主板/创业板/科创板/CDR/北交所", "required": False},
                    "is_hs": {"type": "str", "desc": "是否沪深港通标的 N否 H沪股通 S深股通", "required": False}
                },
                "fields": ["ts_code", "symbol", "name", "area", "industry", "market", "list_date", "list_status"]
            },
            "daily": {
                "name": "日线行情",
                "desc": "获取股票日线行情数据",
                "params": {
                    "ts_code": {"type": "str", "desc": "股票代码，支持多个股票同时提取，逗号分隔", "required": False},
                    "trade_date": {"type": "str", "desc": "交易日期 YYYYMMDD", "required": False},
                    "start_date": {"type": "str", "desc": "开始日期 YYYYMMDD", "required": False},
                    "end_date": {"type": "str", "desc": "结束日期 YYYYMMDD", "required": False}
                },
                "fields": ["ts_code", "trade_date", "open", "high", "low", "close", "pre_close", "change", "pct_chg", "vol", "amount"]
            },
            "index_daily": {
                "name": "指数日线行情",
                "desc": "获取指数日线行情数据",
                "params": {
                    "ts_code": {"type": "str", "desc": "指数代码", "required": False},
                    "trade_date": {"type": "str", "desc": "交易日期 YYYYMMDD", "required": False},
                    "start_date": {"type": "str", "desc": "开始日期 YYYYMMDD", "required": False},
                    "end_date": {"type": "str", "desc": "结束日期 YYYYMMDD", "required": False}
                },
                "fields": ["ts_code", "trade_date", "open", "high", "low", "close", "pre_close", "change", "pct_chg", "vol", "amount"]
            },
            "income": {
                "name": "利润表",
                "desc": "获取上市公司利润表数据",
                "params": {
                    "ts_code": {"type": "str", "desc": "股票代码", "required": True},
                    "period": {"type": "str", "desc": "报告期 YYYYMMDD", "required": False},
                    "start_date": {"type": "str", "desc": "公告开始日期 YYYYMMDD", "required": False},
                    "end_date": {"type": "str", "desc": "公告结束日期 YYYYMMDD", "required": False}
                },
                "fields": ["ts_code", "ann_date", "f_ann_date", "end_date", "report_type", "comp_type", "revenue", "oper_cost", "sell_exp", "admin_exp", "fin_exp", "operate_profit", "total_profit", "income_tax", "n_income"]
            }
        }
        
        if api_name in api_docs:
            return {
                "success": True,
                "data": api_docs[api_name]
            }
        else:
            return {
                "success": False,
                "error": f"API '{api_name}' 不在文档中",
                "available_apis": list(api_docs.keys())
            }

    @mcp.tool()
    def test_connection() -> dict:
        """
        测试 Tushare API 连接是否正常
        
        通过调用交易日历接口来验证 Tushare API 连接状态。
        
        Returns:
            dict: 连接测试结果，包含成功状态和测试数据信息
        """
        try:
            df = pro.trade_cal(exchange='SSE', start_date='20240101', end_date='20240110')
            return {
                "success": True,
                "message": "Tushare API 连接正常",
                "test_result": f"获取到 {len(df)} 条记录"
            }
        except Exception as e:
            return format_error(e)
