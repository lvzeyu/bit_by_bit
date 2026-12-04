import random
import sys
from pathlib import Path

GROUP_COUNT = 4  # ここでグループ数を変更してください。


def usage():
    return f"使い方：python3 {sys.argv[0]} [グループ数]（省略時は{GROUP_COUNT}）"


def fail(message):
    print(f"エラー：{message}", file=sys.stderr)
    raise SystemExit(2)


def main():
    if sys.argv[1:] in (["-h"], ["--help"]):
        print(usage())
        print("name.txt の名簿を、指定した数のグループにランダムに分けます。")
        return
    if len(sys.argv) > 2:
        fail(f"指定できるグループ数は1つです。\n{usage()}")
    try:
        group_count = int(sys.argv[1] if len(sys.argv) == 2 else str(GROUP_COUNT))
    except ValueError:
        fail("グループ数は整数で指定してください。")

    roster = Path(__file__).with_name("name.txt")
    try:
        lines = roster.read_text(encoding="utf-8-sig").splitlines()
    except OSError:
        fail(f"名簿を読み込めませんでした。ファイルを確認してください（{roster}）。")
    except UnicodeError:
        fail("名簿をUTF-8で保存してください。")

    names = [line.strip() for line in lines if line.strip()]
    if not names:
        fail("名簿が空です。name.txt に1行につき1人の氏名を入力してください。")
    if not 1 <= group_count <= len(names):
        fail(f"グループ数は1から{len(names)}までの整数で指定してください。")

    random.shuffle(names)
    for index in range(group_count):
        members = names[index::group_count]
        print(f"グループ{index + 1}（{len(members)}人）　{'、'.join(members)}")


if __name__ == "__main__":
    main()
