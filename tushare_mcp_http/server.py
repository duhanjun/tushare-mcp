"""
Tushare MCP HTTP 服务器主模块

该模块是 Tushare MCP 服务器的入口点，负责：
1. 初始化 FastMCP 服务器
2. 注册所有工具（股票、指数、基金、期货等）
3. 配置认证中间件
4. 启动 HTTP 服务器
"""

from fastmcp import FastMCP
import tushare as ts

try:
    from .config import Config
    from .tools import register_all_tools
    from .auth import create_auth_middleware
except ImportError:
    from config import Config
    from tools import register_all_tools
    from auth import create_auth_middleware

# 初始化 FastMCP 应用，名称从配置中获取
mcp = FastMCP(Config.MCP_NAME)

# 初始化 Tushare Pro API 实例，使用配置中的 Token
pro = ts.pro_api(Config.TUSHARE_TOKEN)

# 注册所有工具到 MCP 服务器
register_all_tools(mcp, pro)


def main():
    """
    服务器主入口函数
    
    该函数完成以下任务：
    1. 打印启动信息
    2. 创建并配置 FastMCP HTTP 应用
    3. 根据配置添加认证中间件（如果启用）
    4. 使用 uvicorn 启动 HTTP 服务器
    """
    print(f"正在启动 {Config.MCP_NAME}...")
    print(f"Tushare Token: {Config.TUSHARE_TOKEN[:10]}***" if Config.TUSHARE_TOKEN else "警告: 未设置 TUSHARE_TOKEN!")
    print(f"服务器地址: http://{Config.MCP_HOST}:{Config.MCP_PORT}{Config.MCP_PATH}")
    
    if Config.MCP_AUTH_ENABLED:
        print(f"认证: 已启用")
        print(f"API Key: {Config.MCP_API_KEY[:8]}...{Config.MCP_API_KEY[-4:]}")
    else:
        print(f"认证: 已禁用")
    
    # 获取 FastMCP 的 HTTP 应用
    app = mcp.http_app()
    
    # 如果启用了认证，添加认证中间件
    if Config.MCP_AUTH_ENABLED:
        app = create_auth_middleware(
            app,
            api_key=Config.MCP_API_KEY,
            auth_enabled=Config.MCP_AUTH_ENABLED
        )
    
    # 导入 uvicorn 并启动服务器
    import uvicorn
    uvicorn.run(
        app,
        host=Config.MCP_HOST,
        port=Config.MCP_PORT
    )


if __name__ == "__main__":
    main()
