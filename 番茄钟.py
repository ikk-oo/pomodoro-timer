"""
番茄钟 - 桌面应用
使用系统原生 WebView2 渲染，独立窗口运行
"""
import os
import sys
import webview

def main():
    # 获取 HTML 文件路径（支持打包后的路径）
    if getattr(sys, 'frozen', False):
        # PyInstaller 打包后
        base_dir = sys._MEIPASS
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__))

    html_path = os.path.join(base_dir, '番茄钟.html')

    if not os.path.exists(html_path):
        # 如果找不到 HTML，使用内嵌内容
        print("错误：找不到 番茄钟.html")
        sys.exit(1)

    with open(html_path, 'r', encoding='utf-8') as f:
        html_content = f.read()

    # 创建桌面窗口
    window = webview.create_window(
        title='🍅 番茄钟 - Pomodoro Timer',
        html=html_content,
        width=940,
        height=750,
        resizable=True,
        min_size=(800, 600),
        text_select=False,
        confirm_close=False,
        easy_drag=False,
    )

    # 启动应用
    webview.start(
        gui='edgechromium',  # Windows 上使用 Edge WebView2
        debug=False,
        http_server=True,
    )

if __name__ == '__main__':
    main()
