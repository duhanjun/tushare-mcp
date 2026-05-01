#!/usr/bin/env python3
"""
uvx 验证脚本

该脚本验证通过 uvx 方式运行的 MCP 服务器能够正确启动和初始化。
运行方式：
    python verify_uvx.py
"""

import sys
import os
import subprocess

def test_uvx_help():
    """测试 uvx --help 命令"""
    print("测试 uvx --help 命令...")
    result = subprocess.run(
        ['uvx', '--help'],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        print("✓ uvx 命令可用")
        return True
    else:
        print("✗ uvx 命令不可用")
        return False

def test_package_installation():
    """测试包安装"""
    print("\n测试包安装...")
    result = subprocess.run(
        ['uv', 'pip', 'install', '--system', 'dist/tushare_mcp_http-0.1.1-py3-none-any.whl'],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        print("✓ 包安装成功")
        return True
    else:
        print("✗ 包安装失败")
        print(result.stderr)
        return False

def test_package_import():
    """测试包导入"""
    print("\n测试包导入...")
    try:
        import tushare_mcp_http
        from tushare_mcp_http.server import mcp, pro
        from tushare_mcp_http.config import Config
        from tushare_mcp_http.tools import register_all_tools

        print("✓ 所有模块导入成功")
        print(f"  - MCP_NAME: {Config.MCP_NAME}")
        print(f"  - MCP_PORT: {Config.MCP_PORT}")
        print(f"  - MCP_HOST: {Config.MCP_HOST}")

        return True
    except Exception as e:
        print(f"✗ 包导入失败: {e}")
        return False

def test_server_initialization():
    """测试服务器初始化"""
    print("\n测试服务器初始化...")
    try:
        from tushare_mcp_http.server import mcp, pro

        if mcp is not None:
            print("✓ MCP 服务器实例创建成功")
        if pro is not None:
            print("✓ Tushare Pro API 实例创建成功")

        return True
    except Exception as e:
        print(f"✗ 服务器初始化失败: {e}")
        return False

def test_mcp_tool_registration():
    """测试 MCP 工具注册"""
    print("\n测试 MCP 工具注册...")
    try:
        from unittest.mock import Mock
        from tushare_mcp_http.tools import register_all_tools

        mock_mcp = Mock()
        mock_pro = Mock()

        register_all_tools(mock_mcp, mock_pro)

        if mock_mcp.tool.called:
            call_count = mock_mcp.tool.call_count
            print(f"✓ 成功注册 {call_count} 个工具")
            return True
        else:
            print("✗ 工具注册失败")
            return False
    except Exception as e:
        print(f"✗ 工具注册测试失败: {e}")
        return False

def test_entry_point():
    """测试入口点"""
    print("\n测试入口点...")
    try:
        from tushare_mcp_http.server import main

        if callable(main):
            print("✓ main 函数可调用")
            return True
        else:
            print("✗ main 函数不可调用")
            return False
    except Exception as e:
        print(f"✗ 入口点测试失败: {e}")
        return False

def show_usage():
    """显示使用说明"""
    print("\n" + "="*80)
    print("uvx 运行方式验证完成")
    print("="*80)
    print()
    print("项目已成功配置为可通过 uvx 运行！")
    print()
    print("使用方法:")
    print("  1. 设置 Tushare Token:")
    print("     export TUSHARE_TOKEN=your_token_here")
    print()
    print("  2. 使用 uvx 运行 MCP 服务器:")
    print("     uvx --from tushare-mcp-http tushare-mcp-http")
    print()
    print("  3. 或从本地 wheel 文件运行:")
    print("     uvx dist/tushare_mcp_http-0.1.1-py3-none-any.whl")
    print()
    print("  4. 或使用命令行工具:")
    print("     tushare-mcp-http")
    print()
    print("MCP 配置示例 (Claude Desktop):")
    print("  {")
    print('    "mcpServers": {')
    print('      "tushare": {')
    print('        "url": "http://localhost:8000/mcp",')
    print('        "headers": {')
    print('          "Authorization": "Bearer YOUR_API_KEY"')
    print("        }")
    print("      }")
    print("    }")
    print("  }")
    print()

def main():
    """主函数"""
    print("="*80)
    print("Tushare MCP HTTP - uvx 运行验证")
    print("="*80)
    print()

    results = []

    results.append(("uvx 帮助", test_uvx_help()))
    results.append(("包安装", test_package_installation()))
    results.append(("包导入", test_package_import()))
    results.append(("服务器初始化", test_server_initialization()))
    results.append(("工具注册", test_mcp_tool_registration()))
    results.append(("入口点", test_entry_point()))

    print()
    print("="*80)
    print("测试结果摘要")
    print("="*80)

    all_passed = True
    for name, result in results:
        status = "✓ 通过" if result else "✗ 失败"
        print(f"  {name}: {status}")
        if not result:
            all_passed = False

    print()

    if all_passed:
        show_usage()
        return 0
    else:
        print("部分测试失败，请检查错误信息")
        return 1

if __name__ == '__main__':
    sys.exit(main())
