"""
命令行入口模块

该模块作为包的命令行入口点，允许通过以下方式运行服务器：
- python -m tushare_mcp_http
- tushare-mcp-http（安装后）
"""

from .server import main

if __name__ == "__main__":
    main()
