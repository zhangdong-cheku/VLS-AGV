"""VLS-AGV 视觉巡线与 BLE 控制上位机一键依赖安装脚本。"""

import os
import subprocess
import sys


def main() -> None:
    req_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "requirements.txt")
    mirrors = [
        ("清华镜像", "https://pypi.tuna.tsinghua.edu.cn/simple"),
        ("中科大镜像", "https://pypi.mirrors.ustc.edu.cn/simple"),
        ("PyPI 官方源", "https://pypi.org/simple"),
    ]

    for name, index_url in mirrors:
        print(f"正在使用 {name} ({index_url}) 安装依赖...")
        cmd = [
            sys.executable,
            "-m",
            "pip",
            "install",
            "--no-cache-dir",
            "--timeout",
            "120",
            "-r",
            req_file,
            "-i",
            index_url,
        ]
        try:
            subprocess.run(cmd, check=True)
            print("\n依赖安装完成！可运行: python camera_stream.py")
            return
        except subprocess.CalledProcessError as exc:
            print(f"通过 {name} 安装失败 (退出码 {exc.returncode})，尝试下一个源...")

    print("\n所有源均安装失败，请手动执行：")
    print(f"  {sys.executable} -m pip install -r {req_file}")
    sys.exit(1)


if __name__ == "__main__":
    main()
