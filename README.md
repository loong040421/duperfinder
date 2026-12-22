# dupefinder

在电脑里找出**内容相同**的重复文件。默认只报告、不动手；加 `--apply` 才真的删除，并且要你输入 `yes` 确认。

## 它是怎么找的

1. 先按文件**大小**分组——大小不同的文件内容不可能相同
2. 大小相同的文件才算 **SHA-256 指纹**
3. 指纹相同的文件，就是重复文件

## 用法

需要 Python 3.10 以上，无第三方依赖。

```sh
python dupefinder.py "C:\Users\you\Downloads"
```

只报告、不删除：

```
找到1组重复文件

第1组: 3个副本，每个16字节
   C:\...\a.txt
   C:\...\b.txt
   C:\...\sub\c.txt

可删除32字节 (保留每组第一个)

这只是报告。要真的删除，请在命令后加--apply
```

真的删除：

```sh
python dupefinder.py "C:\Users\you\Downloads" --apply
```

它会先列报告，再让你输入 `yes` 确认。**删除不进回收站**，并且每组永远保留第一个文件。

## 安全设计

- 默认只报告，不改任何文件
- `--apply` 才删除，且必须输入 `yes`
- 每组保留第一个文件，不会把全部副本删光
- 跳过 `.git` 与符号链接；读不了的文件跳过，不崩

![运行效果](screenshot.png)

## 测试

```sh
pip install pytest
python -m pytest
```

![测试](tests.png)

## 文件

- `dupefinder.py` — 工具本体
- `tests/test_dupefinder.py` — 自动测试
- `LICENSE` — MIT
