# sds_analysis
pdfからテキスト抽出して、SDS情報を抜き出す機能

# 動作環境
Jupyter Lab + Mac book M1

# 依存パッケージ
* [pdfminerをanacondaでインストール](https://anaconda.org/conda-forge/pdfminer)
* pymupdfは[anacondaでインストール](https://anaconda.org/tc06580/pymupdf)できなかったので、[公式ドキュメントを参照](https://pymupdf.readthedocs.io/en/latest/installation.html)
* tesseractのインストールは[こちらを参照](https://rooter.jp/ml/tesseract-with-mac/)
* opencv, pdf2imageもインストールする必要あり

# 実行方法
inputフォルダにスキャンしたいpdfファイルを入れる

その後ルートで以下のコマンド実行
```
ipython main.py
```
pdfから検出されたテキストとして、output.txtがtmpフォルダに出力される。
さらに、pdfから検出された画像がtmpフォルダに出力される。
