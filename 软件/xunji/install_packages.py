"""VLS-AGV 上位机依赖安装脚本（自动优先使用国内镜像安装 requirements.txt）。"""

import os
import subprocess
import sys


def main() -> None:
    req_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "requirements.txt")
    mirrors = [
        ("USTC 镜像", "https://pypi.mirrors.ustc.edu.cn/simple/"),
        ("清华镜像", "https://pypi.tuna.tsinghua.edu.cn/simple/"),
        ("PyPI 官方源", "https://pypi.org/simple/"),
    ]
    for label, url in mirrors:
        print(f"正在通过 {label} 安装依赖 ({req_file})...")
        try:
            subprocess.run(
                [sys.executable, "-m", "pip", "install", "--no-cache-dir", "--timeout", "120", "-r", req_file, "-i", url],
                check=True,
            )
            print("依赖安装完成！可运行: python camera_stream.py")
            return
        except subprocess.CalledProcessError:
            print(f"{label} 安装失败，尝试下一个镜像...")
    sys.exit(1)


if __name__ == "__main__":
    main()
