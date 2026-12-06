# 芥子环产品展示海报

**以 Tag 为核心的长文社区**

一个环，两个世界。写作 · 阅读 · 分享

[下载 60 × 90 cm PDF（2:3）](rinspace-showcase-print.pdf) · [下载 300 dpi 高清 PNG](rinspace-showcase-300dpi.png) · [查看预览](rinspace-showcase-preview.png) · [打开芥子环](https://rinspace.com/)

![芥子环产品海报：四行完整宽屏，依次展示表世界、里世界、在线编辑器与 PDF 阅读器；编辑器展示琳的实际协作，阅读器展示琳的回答与页码引用；底部为官网与 QQ 群二维码。](rinspace-showcase-preview.png)

## 展示内容

四行等高宽屏，依次展示两个世界、写作与阅读。四张画面均为 1920 × 700 的完整工作区，保持原始比例，排布于 60 × 90 cm 竖版海报。

| 位置 | 画面 |
| --- | --- |
| 第一行 · 表世界 | [社区流中的文章与书籍](assets/outer-community-wide.png) |
| 第二行 · 里世界 | [推文](assets/inner-world-wide.png) |
| 第三行 · 在线编辑器 | [源码、PDF 预览与琳的实际协作](assets/editor-with-lin.png) |
| 第四行 · PDF 阅读器 | [阅读，与琳共读](assets/reader-with-lin-wide.png) |

所有产品画面均为完整浏览器视口，只做等比缩放；保留工具栏、页面布局与操作上下文。[截图来源和画幅](source/captures.json)

## 画面来源

表世界与里世界于 2026 年 12 月 5 日从官网截取。表世界展示社区流，里世界在同一画面中保留命名提问与作者的解释。[社区流](https://rinspace.com/) · [命名讨论](https://rinspace.com/p/117394107088485621)

编辑器保留 12 月 4 日已实测的完整宽屏：示例《从一行公式开始》为海报专门撰写，琳实际读取并修改 `main.tex`，随后编译成功。源码、编译预览与琳的对话均为真实结果。[示例源码](source/example.tex) · [实际编译 PDF](source/example.pdf)

PDF 阅读器于 12 月 5 日从官网截取，展示《可测空间》的双页视图、页面导航和琳的问答。琳实际解释了可测空间，并给出可点击的「第 1 页」引用，已实测跳转。[打开阅读器](https://rinspace.com/reader/pdf/publication/article/265)

原有 Logo、官网二维码与 QQ 群二维码保留。产品界面、回复和控件均未重绘。

## 送印

- 主要送印文件为 [rinspace-showcase-print.pdf](rinspace-showcase-print.pdf)，PDF 整页与成品均为 **600 × 900 mm（60 × 90 cm，2:3）**。印店选择「实际大小／100%」即可。
- 印店要求出血时，使用 [3 mm 出血版 PDF](rinspace-showcase-bleed.pdf)：整页 **606 × 906 mm**，裁切框仍为 **600 × 900 mm**。
- 高清 PNG 从主要送印 PDF 导出，**300 dpi，7087 × 10630 像素**，对应 60 × 90 cm 成品，不含出血。
- 字体已嵌入，二维码为矢量；四张截图完整保留、等比排布。
- 先打样，用手机扫官网码、用 QQ 扫群码。官网为 **rinspace.com**，QQ群为 **1060689666**。

## 排版源文件

[排版脚本](source/build-poster.py)使用真实截图和原有 Logo 生成 PDF；字体为 Noto Serif SC 与 Noto Sans SC，版本及校验值见[字体清单](source/font-sources.json)。字体许可：[Serif](source/FONT-NotoSerifSC-OFL.txt) · [Sans](source/FONT-NotoSansSC-OFL.txt)。

```sh
python -m pip install -r source/requirements.txt
python source/fetch-fonts.py /path/to/fonts
python source/build-poster.py --fonts /path/to/fonts
```

如安装了 Poppler 的 `pdftoppm`，脚本会同时生成预览图和 300 dpi 高清 PNG。也可以单独转换现有 PDF：

```sh
pdftoppm -r 300 -png -singlefile rinspace-showcase-print.pdf rinspace-showcase-300dpi
```

[成品核验记录](source/verification.json)：四张完整截图、嵌入字体、尺寸与二维码均已核验。
