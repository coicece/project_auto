import os
import yaml
def read_yaml(file_path):
    """
    读取 YAML 测试数据
    :param file_path: YAML 文件路径
    :return: YAML 文件内容
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"YAML 文件不存在: {file_path}")

    with open(file_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    if data is None:
        raise ValueError(f"YAML 文件内容为空: {file_path}")

    return data