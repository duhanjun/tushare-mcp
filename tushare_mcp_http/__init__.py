"""
Tushare MCP HTTP 服务器包

该包提供基于 Tushare Pro 的 MCP 服务器实现，
支持通过 HTTP 协议为 AI 助手提供金融数据查询服务。

主要模块：
- server: 服务器主模块
- config: 配置管理模块
- auth: 认证中间件模块
- tools: 数据查询工具模块
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your@email.com"

from .server import main
from .config import Config
from .auth import AuthMiddleware

__all__ = ["main", "Config", "AuthMiddleware", "__version__"]
