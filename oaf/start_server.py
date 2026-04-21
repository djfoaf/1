import http.server
import socketserver
import os

# 切换到templates目录
os.chdir('templates')

# 定义端口
PORT = 8000

# 创建服务器
Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"服务器运行在 http://localhost:{PORT}")
    print("按 Ctrl+C 停止服务器")
    httpd.serve_forever()
