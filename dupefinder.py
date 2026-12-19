import argparse
import hashlib
from pathlib import Path


def file_hash(path):
    h =hashlib.sha256()
    with open(path,"rb") as f:
        while True:
            chunk =f.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def main():
    parser =argparse.ArgumentParser(description="找出一个文件夹里的重复文件")
    parser.add_argument("folder",help="要扫描的文件夹")
    args = parser.parse_args()

    root =Path(args.folder)
    if not root.exists():
        print("不存在或不是文件夹：",root)
        return


    by_size = {}
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if ".git" in path.parts:
            continue
        size =path.stat().st_size
        if size not in by_size:
            by_size[size] =[]
        by_size[size].append(path)


    by_hash = {}
    for size, paths in by_size.items():
        if len(paths) <2:
            continue
        for path in paths:
            h =file_hash(path)
            if h not in by_hash:
                by_hash[h] =[]
            by_hash[h].append(path)



    dup_groups =[paths for paths in by_hash.values() if len(paths) > 1]
    if not dup_groups:
        print("没有找到重复文件")
        return

    print(f"找到{len(dup_groups)}组重复文件")
    wasted = 0
    for i, paths in enumerate(dup_groups, start=1):
        size = paths[0].stat().st_size
        wasted +=size * (len(paths) - 1)
        print(f"\n第{i}组: {len(paths)}个副本，每个{size}字节")
        for p in paths:
            print(" ",p)
    print(f"\n可删除{wasted}字节 (保留每组第一个)")
if __name__ == "__main__":
    main()




    

