import math

from PIL import Image, ImageDraw, ImageFont


def draw_text(
    file_path: str = "./images/test.jpg",
    label: str = None,
    text: str = None,
    page: int = 0,
    x_up_left: float = 0,
    y_up_left: float = 0,
    x_down_right: float = 0,
    y_down_right: float = 0,
):
    # Pillowオブジェクトを初期化
    img = Image.open(file_path)
    width, height = img.size

    # 分析結果をパース
    page = math.floor(x_up_left)
    _x_up_left = math.ceil(width * (x_up_left - page))
    _y_up_left = math.ceil(height * (y_up_left - page))
    _x_down_right = math.floor(width * (x_down_right - page))
    _y_down_right = math.floor(height * (y_down_right - page))

    # 結果を画像に書き込む
    d = ImageDraw.Draw(img)

    d.rectangle(
        [(_x_up_left, _y_up_left), (_x_down_right, _y_down_right)],
        outline="red",
        width=3,
    )
    font = ImageFont.truetype("./AppleSDGothicNeo.ttc", 32)
    if label is not None:
        d.text(
            (_x_up_left, _y_up_left + 20), label, fill="red", align="left", font=font
        )

    if text is not None:
        d.text((_x_up_left, _y_up_left + 40), text, fill="red", align="left", font=font)

    # 上書き保存
    img.save(file_path)
