"""Compare jieba's default segmentation with a small user dictionary."""

from pathlib import Path
import sys


PROJECT_DIR = Path(__file__).resolve().parent
ROOT_DIR = PROJECT_DIR.parent

try:
    import jieba
except ModuleNotFoundError:
    # The parent learning workspace keeps an upstream jieba checkout beside
    # this project. A standalone clone should install requirements.txt.
    upstream_checkout = ROOT_DIR / "practice-jieba"
    if not (upstream_checkout / "jieba" / "__init__.py").is_file():
        raise
    sys.path.insert(0, str(upstream_checkout))
    import jieba


TEXT_PATH = PROJECT_DIR / "data" / "yueyanglou.txt"
DOMAIN_USERDICT_PATH = PROJECT_DIR / "data" / "userdict.txt"
YUEYANGLU_USERDICT_PATH = PROJECT_DIR / "data" / "yueyanglou_userdict.txt"
DOMAIN_EXAMPLES = [
    "我们先整理汉语学习者语料标注，再观察词语切分结果。",
    "这个小工具尝试做声调曲线可视化，帮助初学者观察普通话语音。",
    "中文信息处理方向会用到语言材料和计算方法。",
]


def read_paragraphs() -> list[str]:
    text = TEXT_PATH.read_text(encoding="utf-8")
    return [paragraph.strip() for paragraph in text.split("\n\n") if paragraph.strip()]


def show_segments(title: str, texts: list[str], tokenizer) -> None:
    print(f"\n{title}")
    for text in texts:
        print("原文：" + text)
        print("分词：" + " / ".join(tokenizer.lcut(text)))


def main() -> None:
    paragraphs = read_paragraphs()

    show_segments("领域短句：默认词典", DOMAIN_EXAMPLES, jieba.Tokenizer())
    domain_tokenizer = jieba.Tokenizer()
    domain_tokenizer.load_userdict(str(DOMAIN_USERDICT_PATH))
    show_segments("领域短句：加载自定义词典后", DOMAIN_EXAMPLES, domain_tokenizer)

    show_segments("《岳阳楼记》：默认词典", paragraphs, jieba.Tokenizer())
    classical_tokenizer = jieba.Tokenizer()
    classical_tokenizer.load_userdict(str(YUEYANGLU_USERDICT_PATH))
    show_segments("《岳阳楼记》：加载自定义词典后", paragraphs, classical_tokenizer)


if __name__ == "__main__":
    main()
