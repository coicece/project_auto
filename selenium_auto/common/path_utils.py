from pathlib import Path

#Path(__file__)表示当前文件：
#下面一句是获得绝对路径
BASE_DIR = Path(__file__).resolve().parents[1]


def get_data_path(*paths):
    """
    获取 test_data 下的数据文件路径
    :param paths: test_data 下的路径片段
    :return: 完整数据文件路径字符串
    """
    return str(BASE_DIR / "test_data" / Path(*paths))