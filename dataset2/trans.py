import os

# 1. 配置你要处理的目录
folder_path = 'D:\yolo\dataset2\val\labels'  # TODO: 替换为你的目录

# 2. 定义映射关系：原分类 → 新分类
mapping = {
    '0': '80',
    '1': '81',
    '2': '82',
    '3': '83'
}

# 3. 遍历目录下所有 .txt 文件
for filename in os.listdir(folder_path):
    if not filename.endswith('.txt'):
        continue
    file_path = os.path.join(folder_path, filename)

    # 4. 读取并处理每一行
    new_lines = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split()
            if not parts:
                continue
            cls = parts[0]
            # 如果该类别在映射表中，则替换
            if cls in mapping:
                parts[0] = mapping[cls]
            # 重新拼接为一行
            new_lines.append(' '.join(parts))

    # 5. 将替换后的内容写回原文件（也可以写到新文件以做备份）
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(new_lines))

    print(f'Processed {filename}')