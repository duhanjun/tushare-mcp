"""
配置模块

该模块负责从环境变量中读取和配置服务器的各项参数。
支持通过环境变量自定义服务器行为，包括：
- Tushare API Token
- 服务器监听地址和端口
- API 认证密钥
- 认证功能开关

环境变量说明：
- TUSHARE_TOKEN: Tushare Pro API Token（必填）
- MCP_HOST: 服务器监听地址，默认 0.0.0.0
- MCP_PORT: 服务器监听端口，默认 8000
- MCP_PATH: MCP 服务路径，默认 /mcp
- MCP_NAME: MCP 服务名称，默认 tushare-mcp-http
- MCP_API_KEY: API 认证密钥，未设置时自动生成随机密钥
- MCP_AUTH_ENABLED: 是否启用认证，默认 true
"""

import os
import secrets
from dataclasses import dataclass


def _get_or_generate_api_key() -> str:
    """
    获取或生成 API Key
    
    如果环境变量 MCP_API_KEY 已设置，则使用其值。
    否则自动生成一个随机的安全密钥。
    
    Returns:
        str: API Key 字符串
    """
    key = os.getenv('MCP_API_KEY', '')
    if not key:
        key = secrets.token_urlsafe(32)
    return key


@dataclass
class Config:
    """
    服务器配置类
    
    使用 dataclass 存储所有配置项，所有值从环境变量读取，
    提供了合理的默认值。
    """
    
    # Tushare API Token，从环境变量读取，必填
    TUSHARE_TOKEN: str = os.getenv('TUSHARE_TOKEN', '')
    
    # 服务器监听地址，默认 0.0.0.0（监听所有网卡）
    MCP_HOST: str = os.getenv('MCP_HOST', '0.0.0.0')
    
    # 服务器监听端口，默认 8000
    MCP_PORT: int = int(os.getenv('MCP_PORT', '8000'))
    
    # MCP 服务路径，默认 /mcp
    MCP_PATH: str = os.getenv('MCP_PATH', '/mcp')
    
    # MCP 服务名称，用于显示和标识
    MCP_NAME: str = os.getenv('MCP_NAME', 'tushare-mcp-http')
    
    # API 认证密钥，用于保护 API 访问安全
    MCP_API_KEY: str = _get_or_generate_api_key()
    
    # 是否启用认证，默认启用以保证安全
    MCP_AUTH_ENABLED: bool = os.getenv('MCP_AUTH_ENABLED', 'true').lower() == 'true'
