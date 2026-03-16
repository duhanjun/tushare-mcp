"""
宏观经济工具模块

该模块提供与宏观经济相关的数据查询工具：
- get_cn_cpi: 获取中国CPI居民消费价格指数
- get_cn_ppi: 获取中国PPI工业生产者出厂价格指数
- get_cn_gdp: 获取中国GDP国内生产总值
- get_cn_pmi: 获取中国PMI采购经理指数
- get_cn_m: 获取货币供应量数据
- get_shibor: 获取Shibor上海银行间同业拆借利率
- get_lpr: 获取LPR贷款市场报价利率
"""

try:
    from .base import format_response, format_error
except ImportError:
    from base import format_response, format_error


def register_macro_tools(mcp, pro):
    """
    注册宏观经济相关工具到 MCP 服务器
    
    Args:
        mcp: FastMCP 服务器实例
        pro: Tushare Pro API 实例
    """
    @mcp.tool()
    def get_cn_cpi(month: str = '', start_month: str = '', 
                   end_month: str = '') -> dict:
        """
        获取中国CPI居民消费价格指数数据
        
        Args:
            month: 月份 YYYYMM
            start_month: 开始月份 YYYYMM
            end_month: 结束月份 YYYYMM
        
        Returns:
            dict: 中国CPI数据
        """
        try:
            df = pro.cn_cpi(
                month=month,
                start_month=start_month,
                end_month=end_month
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_cn_ppi(month: str = '', start_month: str = '', 
                   end_month: str = '') -> dict:
        """
        获取中国PPI工业生产者出厂价格指数数据
        
        Args:
            month: 月份 YYYYMM
            start_month: 开始月份 YYYYMM
            end_month: 结束月份 YYYYMM
        
        Returns:
            dict: 中国PPI数据
        """
        try:
            df = pro.cn_ppi(
                month=month,
                start_month=start_month,
                end_month=end_month
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_cn_gdp(quarter: str = '', start_quarter: str = '', 
                   end_quarter: str = '') -> dict:
        """
        获取中国GDP国内生产总值数据
        
        Args:
            quarter: 季度 YYYYQ1/YYYYQ2/YYYYQ3/YYYYQ4
            start_quarter: 开始季度
            end_quarter: 结束季度
        
        Returns:
            dict: 中国GDP数据
        """
        try:
            df = pro.cn_gdp(
                quarter=quarter,
                start_quarter=start_quarter,
                end_quarter=end_quarter
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_cn_pmi(month: str = '', start_month: str = '', 
                   end_month: str = '') -> dict:
        """
        获取中国PMI采购经理指数数据
        
        Args:
            month: 月份 YYYYMM
            start_month: 开始月份 YYYYMM
            end_month: 结束月份 YYYYMM
        
        Returns:
            dict: 中国PMI数据
        """
        try:
            df = pro.cn_pmi(
                month=month,
                start_month=start_month,
                end_month=end_month
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_cn_m(month: str = '', start_month: str = '', 
                 end_month: str = '') -> dict:
        """
        获取中国货币供应量数据
        
        Args:
            month: 月份 YYYYMM
            start_month: 开始月份 YYYYMM
            end_month: 结束月份 YYYYMM
        
        Returns:
            dict: 中国货币供应量数据
        """
        try:
            df = pro.cn_m(
                month=month,
                start_month=start_month,
                end_month=end_month
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_shibor(date: str = '', start_date: str = '', 
                   end_date: str = '') -> dict:
        """
        获取上海银行间同业拆放利率数据
        
        Args:
            date: 日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: Shibor数据
        """
        try:
            df = pro.shibor(
                date=date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_shibor_quote(date: str = '', start_date: str = '', 
                         end_date: str = '') -> dict:
        """
        获取Shibor报价数据
        
        Args:
            date: 日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: Shibor报价数据
        """
        try:
            df = pro.shibor_quote(
                date=date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_lpr(date: str = '', start_date: str = '', 
                end_date: str = '') -> dict:
        """
        获取贷款市场报价利率数据
        
        Args:
            date: 日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: LPR数据
        """
        try:
            df = pro.lpr(
                date=date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_libor(date: str = '', start_date: str = '', 
                  end_date: str = '') -> dict:
        """
        获取伦敦银行间同业拆借利率数据
        
        Args:
            date: 日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: Libor数据
        """
        try:
            df = pro.libor(
                date=date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)

    @mcp.tool()
    def get_hibor(date: str = '', start_date: str = '', 
                  end_date: str = '') -> dict:
        """
        获取香港银行间同业拆借利率数据
        
        Args:
            date: 日期 YYYYMMDD
            start_date: 开始日期 YYYYMMDD
            end_date: 结束日期 YYYYMMDD
        
        Returns:
            dict: Hibor数据
        """
        try:
            df = pro.hibor(
                date=date,
                start_date=start_date,
                end_date=end_date
            )
            return format_response(df)
        except Exception as e:
            return format_error(e)
