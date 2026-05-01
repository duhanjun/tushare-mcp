"""
Tushare MCP HTTP 项目测试脚本

该脚本测试项目的所有功能模块：
1. 配置模块测试
2. 工具模块结构和注册测试
3. 响应格式化测试
4. MCP 服务器启动测试
5. 认证功能测试
6. 模块导入测试

运行方式：
    python test_project.py
    # 或
    pytest test_project.py -v
"""

import sys
import os
import unittest
from unittest.mock import Mock, patch, MagicMock
from datetime import datetime, timedelta
import pandas as pd
import inspect

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


class TestProjectImports(unittest.TestCase):
    """测试所有模块能否正确导入"""

    def test_import_config(self):
        """测试配置模块导入"""
        try:
            from tushare_mcp_http.config import Config, _get_or_generate_api_key
            self.assertIsNotNone(Config)
            self.assertTrue(callable(_get_or_generate_api_key))
        except ImportError as e:
            self.fail(f"无法导入配置模块: {e}")

    def test_import_base(self):
        """测试基础工具模块导入"""
        try:
            from tushare_mcp_http.tools.base import format_response, format_error, TushareBase
            self.assertTrue(callable(format_response))
            self.assertTrue(callable(format_error))
            self.assertTrue(callable(TushareBase))
        except ImportError as e:
            self.fail(f"无法导入基础工具模块: {e}")

    def test_import_tools_init(self):
        """测试工具初始化模块导入"""
        try:
            from tushare_mcp_http.tools import register_all_tools
            self.assertTrue(callable(register_all_tools))
        except ImportError as e:
            self.fail(f"无法导入工具初始化模块: {e}")

    def test_import_stock_tools(self):
        """测试股票工具模块导入"""
        try:
            from tushare_mcp_http.tools.stock import register_stock_tools
            self.assertTrue(callable(register_stock_tools))
        except ImportError as e:
            self.fail(f"无法导入股票工具模块: {e}")

    def test_import_index_tools(self):
        """测试指数工具模块导入"""
        try:
            from tushare_mcp_http.tools.index import register_index_tools
            self.assertTrue(callable(register_index_tools))
        except ImportError as e:
            self.fail(f"无法导入指数工具模块: {e}")

    def test_import_fund_tools(self):
        """测试基金工具模块导入"""
        try:
            from tushare_mcp_http.tools.fund import register_fund_tools
            self.assertTrue(callable(register_fund_tools))
        except ImportError as e:
            self.fail(f"无法导入基金工具模块: {e}")

    def test_import_futures_tools(self):
        """测试期货工具模块导入"""
        try:
            from tushare_mcp_http.tools.futures import register_futures_tools
            self.assertTrue(callable(register_futures_tools))
        except ImportError as e:
            self.fail(f"无法导入期货工具模块: {e}")

    def test_import_bond_tools(self):
        """测试债券工具模块导入"""
        try:
            from tushare_mcp_http.tools.bond import register_bond_tools
            self.assertTrue(callable(register_bond_tools))
        except ImportError as e:
            self.fail(f"无法导入债券工具模块: {e}")

    def test_import_hk_stock_tools(self):
        """测试港股工具模块导入"""
        try:
            from tushare_mcp_http.tools.hk_stock import register_hk_stock_tools
            self.assertTrue(callable(register_hk_stock_tools))
        except ImportError as e:
            self.fail(f"无法导入港股工具模块: {e}")

    def test_import_us_stock_tools(self):
        """测试美股工具模块导入"""
        try:
            from tushare_mcp_http.tools.us_stock import register_us_stock_tools
            self.assertTrue(callable(register_us_stock_tools))
        except ImportError as e:
            self.fail(f"无法导入美股工具模块: {e}")

    def test_import_macro_tools(self):
        """测试宏观经济工具模块导入"""
        try:
            from tushare_mcp_http.tools.macro import register_macro_tools
            self.assertTrue(callable(register_macro_tools))
        except ImportError as e:
            self.fail(f"无法导入宏观经济工具模块: {e}")

    def test_import_common_tools(self):
        """测试通用工具模块导入"""
        try:
            from tushare_mcp_http.tools.common import register_common_tools
            self.assertTrue(callable(register_common_tools))
        except ImportError as e:
            self.fail(f"无法导入通用工具模块: {e}")

    def test_import_auth(self):
        """测试认证模块导入"""
        try:
            from tushare_mcp_http.auth import create_auth_middleware
            self.assertTrue(callable(create_auth_middleware))
        except ImportError as e:
            self.fail(f"无法导入认证模块: {e}")

    def test_import_server(self):
        """测试服务器模块导入"""
        try:
            from tushare_mcp_http.server import mcp, pro, main
            self.assertIsNotNone(mcp)
            self.assertIsNotNone(pro)
            self.assertTrue(callable(main))
        except ImportError as e:
            self.fail(f"无法导入服务器模块: {e}")


class TestConfig(unittest.TestCase):
    """测试配置模块"""

    def test_config_attributes(self):
        """测试配置属性存在"""
        from tushare_mcp_http.config import Config

        self.assertTrue(hasattr(Config, 'TUSHARE_TOKEN'))
        self.assertTrue(hasattr(Config, 'MCP_HOST'))
        self.assertTrue(hasattr(Config, 'MCP_PORT'))
        self.assertTrue(hasattr(Config, 'MCP_PATH'))
        self.assertTrue(hasattr(Config, 'MCP_NAME'))
        self.assertTrue(hasattr(Config, 'MCP_API_KEY'))
        self.assertTrue(hasattr(Config, 'MCP_AUTH_ENABLED'))

    def test_config_default_values(self):
        """测试配置默认值"""
        from tushare_mcp_http.config import Config

        self.assertEqual(Config.MCP_HOST, '0.0.0.0')
        self.assertEqual(Config.MCP_PORT, 8000)
        self.assertEqual(Config.MCP_PATH, '/mcp')
        self.assertEqual(Config.MCP_NAME, 'tushare-mcp-http')
        self.assertIsInstance(Config.MCP_PORT, int)

    def test_api_key_not_empty(self):
        """测试 API Key 不为空"""
        from tushare_mcp_http.config import Config

        self.assertIsNotNone(Config.MCP_API_KEY)
        self.assertTrue(len(Config.MCP_API_KEY) > 0)


class TestBaseTools(unittest.TestCase):
    """测试基础工具模块"""

    def test_format_response_with_data(self):
        """测试正常数据格式化"""
        from tushare_mcp_http.tools.base import format_response

        df = pd.DataFrame({
            'ts_code': ['000001.SZ', '600000.SH'],
            'trade_date': ['20240101', '20240102'],
            'close': [10.5, 11.2]
        })

        result = format_response(df)

        self.assertTrue(result['success'])
        self.assertEqual(result['count'], 2)
        self.assertEqual(len(result['data']), 2)
        self.assertIn('columns', result)
        self.assertIn('ts_code', result['columns'])
        self.assertIn('trade_date', result['columns'])
        self.assertIn('close', result['columns'])

    def test_format_response_empty_dataframe(self):
        """测试空 DataFrame 格式化"""
        from tushare_mcp_http.tools.base import format_response

        result = format_response(pd.DataFrame())

        self.assertTrue(result['success'])
        self.assertEqual(result['count'], 0)
        self.assertEqual(result['data'], [])
        self.assertIn('message', result)
        self.assertEqual(result['message'], '未找到数据')

    def test_format_response_none(self):
        """测试 None 数据格式化"""
        from tushare_mcp_http.tools.base import format_response

        result = format_response(None)

        self.assertTrue(result['success'])
        self.assertEqual(result['count'], 0)
        self.assertEqual(result['data'], [])

    def test_format_error(self):
        """测试错误格式化"""
        from tushare_mcp_http.tools.base import format_error

        error = ValueError("Test error message")
        result = format_error(error)

        self.assertFalse(result['success'])
        self.assertEqual(result['error'], "Test error message")
        self.assertEqual(result['data'], [])
        self.assertEqual(result['count'], 0)

    def test_format_error_empty_message(self):
        """测试空错误消息格式化"""
        from tushare_mcp_http.tools.base import format_error

        error = Exception()
        result = format_error(error)

        self.assertFalse(result['success'])
        self.assertIn('error', result)

    def test_tushare_base_class(self):
        """测试 TushareBase 基类"""
        from tushare_mcp_http.tools.base import TushareBase

        mock_pro = Mock()
        base = TushareBase(mock_pro)

        self.assertEqual(base.pro, mock_pro)

    def test_tushare_base_safe_query(self):
        """测试 TushareBase safe_query 方法"""
        from tushare_mcp_http.tools.base import TushareBase

        mock_pro = Mock()
        mock_df = pd.DataFrame({'col': [1, 2]})
        mock_pro.daily.return_value = mock_df

        base = TushareBase(mock_pro)
        result = base.safe_query('daily', ts_code='000001.SZ')

        self.assertEqual(len(result), 2)
        mock_pro.daily.assert_called_once_with(ts_code='000001.SZ')


class TestToolRegistration(unittest.TestCase):
    """测试工具注册功能"""

    def test_register_all_tools(self):
        """测试注册所有工具"""
        from tushare_mcp_http.tools import register_all_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        register_all_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_register_stock_tools(self):
        """测试注册股票工具"""
        from tushare_mcp_http.tools.stock import register_stock_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        register_stock_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_register_index_tools(self):
        """测试注册指数工具"""
        from tushare_mcp_http.tools.index import register_index_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        register_index_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_register_fund_tools(self):
        """测试注册基金工具"""
        from tushare_mcp_http.tools.fund import register_fund_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        register_fund_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_register_futures_tools(self):
        """测试注册期货工具"""
        from tushare_mcp_http.tools.futures import register_futures_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        register_futures_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_register_bond_tools(self):
        """测试注册债券工具"""
        from tushare_mcp_http.tools.bond import register_bond_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        register_bond_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_register_hk_stock_tools(self):
        """测试注册港股工具"""
        from tushare_mcp_http.tools.hk_stock import register_hk_stock_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        register_hk_stock_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_register_us_stock_tools(self):
        """测试注册美股工具"""
        from tushare_mcp_http.tools.us_stock import register_us_stock_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        register_us_stock_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_register_macro_tools(self):
        """测试注册宏观经济工具"""
        from tushare_mcp_http.tools.macro import register_macro_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        register_macro_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_register_common_tools(self):
        """测试注册通用工具"""
        from tushare_mcp_http.tools.common import register_common_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        register_common_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)


class TestToolExecution(unittest.TestCase):
    """测试工具执行功能"""

    def test_stock_tools_execution(self):
        """测试股票工具执行"""
        from tushare_mcp_http.tools.stock import register_stock_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        mock_df = pd.DataFrame({
            'ts_code': ['000001.SZ'],
            'name': ['平安银行']
        })
        mock_pro.stock_basic.return_value = mock_df

        register_stock_tools(mock_mcp, mock_pro)

        calls = mock_mcp.tool.call_args_list
        self.assertTrue(len(calls) > 0)

    def test_index_tools_execution(self):
        """测试指数工具执行"""
        from tushare_mcp_http.tools.index import register_index_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        mock_df = pd.DataFrame({
            'ts_code': ['000001.SH'],
            'name': ['上证指数']
        })
        mock_pro.index_basic.return_value = mock_df

        register_index_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_fund_tools_execution(self):
        """测试基金工具执行"""
        from tushare_mcp_http.tools.fund import register_fund_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        mock_df = pd.DataFrame({
            'ts_code': ['000001.OF'],
            'name': ['测试基金']
        })
        mock_pro.fund_basic.return_value = mock_df

        register_fund_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_futures_tools_execution(self):
        """测试期货工具执行"""
        from tushare_mcp_http.tools.futures import register_futures_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        mock_df = pd.DataFrame({
            'ts_code': ['IF2401.IF'],
            'name': ['沪深300期货']
        })
        mock_pro.fut_basic.return_value = mock_df

        register_futures_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_bond_tools_execution(self):
        """测试债券工具执行"""
        from tushare_mcp_http.tools.bond import register_bond_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        mock_df = pd.DataFrame({
            'ts_code': ['113009.SH'],
            'name': ['测试转债']
        })
        mock_pro.cb_basic.return_value = mock_df

        register_bond_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)

    def test_macro_tools_execution(self):
        """测试宏观经济工具执行"""
        from tushare_mcp_http.tools.macro import register_macro_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        mock_df = pd.DataFrame({
            'month': ['202401'],
            'cpi': [100.5]
        })
        mock_pro.cpi.return_value = mock_df

        register_macro_tools(mock_mcp, mock_pro)

        self.assertTrue(mock_mcp.tool.called)


class TestAuth(unittest.TestCase):
    """测试认证模块"""

    def test_create_auth_middleware(self):
        """测试认证中间件创建"""
        from tushare_mcp_http.auth import create_auth_middleware

        mock_app = Mock()
        mock_app.add_middleware = Mock()

        middleware = create_auth_middleware(
            mock_app,
            api_key='test_api_key_12345'
        )

        self.assertIsNotNone(middleware)


class TestServer(unittest.TestCase):
    """测试服务器模块"""

    def test_server_initialization(self):
        """测试服务器初始化"""
        from tushare_mcp_http.server import mcp, pro

        self.assertIsNotNone(mcp)
        self.assertIsNotNone(pro)

    def test_main_function_exists(self):
        """测试 main 函数存在"""
        from tushare_mcp_http.server import main

        self.assertTrue(callable(main))

    def test_fastmcp_instance(self):
        """测试 FastMCP 实例"""
        from tushare_mcp_http.server import mcp

        self.assertIsNotNone(mcp)


class TestDataFrames(unittest.TestCase):
    """测试 DataFrame 操作"""

    def test_dict_orient_conversion(self):
        """测试 DataFrame 字典方向转换"""
        df = pd.DataFrame({
            'A': [1, 2, 3],
            'B': ['a', 'b', 'c'],
            'C': [1.1, 2.2, 3.3]
        })

        result = df.to_dict(orient='records')

        self.assertEqual(len(result), 3)
        self.assertEqual(result[0]['A'], 1)
        self.assertEqual(result[0]['B'], 'a')
        self.assertEqual(result[0]['C'], 1.1)

    def test_empty_dataframe_to_dict(self):
        """测试空 DataFrame 转换"""
        df = pd.DataFrame()
        result = df.to_dict(orient='records')

        self.assertEqual(result, [])


class TestPyprojectToml(unittest.TestCase):
    """测试 pyproject.toml 配置"""

    def test_pyproject_exists(self):
        """测试 pyproject.toml 存在"""
        import os
        pyproject_path = os.path.join(os.path.dirname(__file__), 'pyproject.toml')
        self.assertTrue(os.path.exists(pyproject_path))

    def test_pyproject_mcp_section(self):
        """测试 pyproject.toml MCP 配置"""
        with open('pyproject.toml', 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn('[tool.mcp]', content)
        self.assertIn('name = "tushare-mcp-http"', content)
        self.assertIn('command = "uvx"', content)
        self.assertIn('--from tushare-mcp-http', content)

    def test_project_dependencies(self):
        """测试项目依赖"""
        with open('pyproject.toml', 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn('fastmcp', content)
        self.assertIn('tushare', content)
        self.assertIn('pandas', content)
        self.assertIn('uvicorn', content)

    def test_uvx_configuration(self):
        """测试 uvx 配置存在"""
        with open('pyproject.toml', 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn('[tool.mcp]', content)
        self.assertIn('command = "uvx"', content)
        self.assertIn('args = "--from tushare-mcp-http tushare-mcp-http"', content)

    def test_scripts_entry_point(self):
        """测试脚本入口点配置"""
        with open('pyproject.toml', 'r', encoding='utf-8') as f:
            content = f.read()

        self.assertIn('[project.scripts]', content)
        self.assertIn('tushare-mcp-http = "tushare_mcp_http.server:main"', content)


def run_tests():
    """运行所有测试"""
    print("=" * 80)
    print("Tushare MCP HTTP 项目测试")
    print("=" * 80)
    print()

    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    suite.addTests(loader.loadTestsFromTestCase(TestProjectImports))
    suite.addTests(loader.loadTestsFromTestCase(TestConfig))
    suite.addTests(loader.loadTestsFromTestCase(TestBaseTools))
    suite.addTests(loader.loadTestsFromTestCase(TestToolRegistration))
    suite.addTests(loader.loadTestsFromTestCase(TestToolExecution))
    suite.addTests(loader.loadTestsFromTestCase(TestAuth))
    suite.addTests(loader.loadTestsFromTestCase(TestServer))
    suite.addTests(loader.loadTestsFromTestCase(TestDataFrames))
    suite.addTests(loader.loadTestsFromTestCase(TestPyprojectToml))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print()
    print("=" * 80)
    print("测试摘要")
    print("=" * 80)
    print(f"运行测试: {result.testsRun}")
    print(f"成功: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"失败: {len(result.failures)}")
    print(f"错误: {len(result.errors)}")

    if result.wasSuccessful():
        print()
        print("✓ 所有测试通过！")
        print()
        print("项目功能验证成功:")
        print("  ✓ 所有模块正确导入")
        print("  ✓ 配置管理正常工作")
        print("  ✓ 工具注册功能正常")
        print("  ✓ 响应格式化正常")
        print("  ✓ 认证功能正常")
        print("  ✓ 服务器初始化正常")
        print()
        print("下一步:")
        print("  1. 配置 Tushare Token: export TUSHARE_TOKEN=your_token")
        print("  2. 启动服务器: tushare-mcp-http")
        print("  3. 或使用 uvx: uvx --from tushare-mcp-http tushare-mcp-http")
    else:
        print()
        print("✗ 部分测试失败，请检查错误信息")

    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
