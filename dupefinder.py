import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="找出一个文件夹里的重复文件")
    parser.add_argument("folder",help="要扫描的文件夹")
    args =parser.parse_args()

    root =Path(args.folder)

    if not root.exists():
        print("文件夹不存在",root)
        return

    count =0
    total =0

    for path in root.rglob("*"):
        if not path.is_file():
            continue
        count +=1
        total +=path.stat().st_size

    print("扫描了",count, "个文件，共" ,total, "字节")


if __name__ == "__main__":
    main()