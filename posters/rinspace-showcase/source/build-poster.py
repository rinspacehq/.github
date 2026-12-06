from pathlib import Path
import shutil
import subprocess
from urllib.parse import urlsplit

from fontTools import subset
from fontTools.ttLib import TTFont as OpenTypeFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image
from pypdf import PdfReader, PdfWriter, Transformation
from pypdf.generic import NameObject, RectangleObject
import qrcode
from reportlab.lib.colors import CMYKColor, HexColor, white
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

import argparse
import tempfile
parser = argparse.ArgumentParser(description='Build the Rinspace writing, reading and sharing poster.')
parser.add_argument('--fonts', type=Path, required=True, help='Directory containing the two verified Noto SC variable TTF files.')
args = parser.parse_args()
output = Path(__file__).resolve().parents[1]
assets = output / 'assets'
links_data = __import__('json').loads((output / 'source/links.json').read_text())
stage = Path(tempfile.mkdtemp(prefix='rinspace-poster-build-'))
(stage / 'fonts').mkdir()
site = links_data['website']
qq = links_data['qqGroup']
assert urlsplit(site).hostname == 'rinspace.com'
assert urlsplit(qq).scheme == 'https' and urlsplit(qq).hostname == 'qm.qq.com'

wide_views = [
    ('表世界', '文章与书籍', 'outer-community-wide.png', 700),
    ('里世界', '推文', 'inner-world-wide.png', 700),
    ('在线编辑器', '写作，与琳协作', 'editor-with-lin.png', 700),
    ('PDF 阅读器', '阅读，与琳共读', 'reader-with-lin-wide.png', 700),
]
links = [('扫码体验','rinspace.com',site),('加入 QQ 群','群号 1060689666',qq)]
brand='芥子环'
slogan='一个环，两个世界。'
positioning='以 Tag 为核心的长文社区'
value='写作 · 阅读 · 分享'
characters=brand+'Rinspace'+slogan+positioning+value+'表世界里世界'+''.join(''.join(row[:2]) for row in wide_views)+''.join(''.join(row[:2]) for row in links)
for role, family, weight in [('Display','NotoSerifSC',640),('Label','NotoSansSC',620),('Body','NotoSansSC',470)]:
    font_file = args.fonts / f'{family}.ttf'
    expected = {'NotoSerifSC':'050080d9255a86808f2945bffac582b31ef32bc36411ce29563b4961670c66f9', 'NotoSansSC':'a3041811a78c361b1de50f953c805e0244951c21c5bd412f7232ef0d899af0da'}[family]
    assert __import__('hashlib').sha256(font_file.read_bytes()).hexdigest() == expected, family
    font = OpenTypeFont(font_file)
    selection=subset.Subsetter()
    selection.populate(text=characters)
    selection.subset(font)
    static=instantiateVariableFont(font,{'wght':weight},inplace=True)
    for entry in static['name'].names:
        if entry.nameID==6: entry.string=f'{family}-{weight}'
    filename=stage/'fonts'/f'{role}.ttf'
    static.save(filename)
    pdfmetrics.registerFont(TTFont(role,str(filename)))

width,height,bleed=600,900,3
screen_width=500
screen_left=(width-screen_width)/2
footer_top=846
product_bottom=842
page=((width+bleed*2)*mm,(height+bleed*2)*mm)
ink=HexColor('#152D40')
secondary=HexColor('#38546B')
paper=HexColor('#F2F5F6')
navy=HexColor('#122D43')
muted=HexColor('#C1D6E3')
outline=HexColor('#365871')

poster=canvas.Canvas(str(stage/'unboxed-product.pdf'),pagesize=page,initialFontName='Body',pageCompression=1)
poster.setTitle('芥子环 · 一个环，两个世界。')
poster.setAuthor('Rinspace')
poster.setSubject('芥子环产品展示海报：以 Tag 为核心的长文社区，写作、阅读与分享，600 × 900 mm 竖版')

def x(mm_value): return (bleed+mm_value)*mm

def y(mm_value): return (height+bleed-mm_value)*mm

def wording(label,left,baseline,size,face,color=ink,limit=None):
    if limit is not None: assert pdfmetrics.stringWidth(label,face,size*mm)<=limit*mm,label
    poster.setFillColor(color)
    poster.setFont(face,size*mm)
    poster.drawString(x(left),y(baseline),label)

def picture(picture_input,left,top,w,h,mask=None):
    poster.drawImage(picture_input,x(left),y(top+h),w*mm,h*mm,mask=mask)

def product_screen(shot,left,top,w,h):
    assert shot.is_file(),shot
    i=Image.open(shot).convert('RGB')
    assert abs(i.height/i.width-h/w)<0.016,(shot,i.size)
    poster.setFillColor(outline)
    poster.roundRect(x(left-1.1),y(top+h+1.1),(w+2.2)*mm,(h+2.2)*mm,6.0*mm,stroke=0,fill=1)
    poster.saveState()
    shape=poster.beginPath()
    shape.roundRect(x(left),y(top+h),w*mm,h*mm,5.2*mm)
    poster.clipPath(shape,stroke=0,fill=0)
    picture(ImageReader(i),left,top,w,h)
    poster.restoreState()

def qr(payload,left,top,side):
    code=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q,border=4)
    code.add_data(payload)
    code.make(fit=True)
    cells=code.get_matrix()
    step=side/len(cells)
    poster.setFillColor(white)
    poster.rect(x(left),y(top+side),side*mm,side*mm,stroke=0,fill=1)
    poster.setFillColor(CMYKColor(0,0,0,1))
    path=poster.beginPath()
    for row,col_values in enumerate(cells):
        first=None
        for col,value in enumerate([*col_values,False]):
            if value and first is None: first=col
            if not value and first is not None:
                path.rect(x(left+first*step),y(top+(row+1)*step),(col-first)*step*mm,step*mm)
                first=None
    poster.drawPath(path,stroke=0,fill=1)
    if payload==site:
        poster.linkURL(site,(x(left),y(top+side),x(left+side),y(top)),relative=0)

poster.setFillColor(paper)
poster.rect(0,0,*page,stroke=0,fill=1)
poster.setFillColor(navy)
poster.rect(0,y(product_bottom),page[0],(product_bottom-52)*mm,stroke=0,fill=1)

picture(str(assets/'rinspace-mark.png'),50,7,18,18,mask='auto')
wording(brand,75,21,9.5,'Display')
wording('Rinspace',111,20.4,6,'Body',secondary)
wording(slogan,50,47,28,'Display',limit=500)
positioning_width = pdfmetrics.stringWidth(positioning, 'Label', 7*mm)/mm
wording(positioning,550-positioning_width,20.4,7,'Label',limit=200)
value_width = pdfmetrics.stringWidth(value, 'Body', 6*mm)/mm
wording(value,550-value_width,36,6,'Body',secondary,limit=130)

# Four equal, undistorted desktop viewports fitted to the 60 x 90 cm format.
top = 65
for title, detail, filename, viewport_height in wide_views:
    h = screen_width*viewport_height/1920
    wording(title,screen_left,top-4.5,8.5,'Label',white,limit=95)
    wording(detail,screen_left+100,top-4.5,6,'Body',muted,limit=400)
    product_screen(assets/filename,screen_left,top,screen_width,h)
    last_screen_bottom = top+h
    top += h+15
assert last_screen_bottom <= product_bottom, 'Product screens must not overlap the QR footer'
for center,(action,info,target) in zip((width/4,width*3/4),links):
    label_width=max(pdfmetrics.stringWidth(action,'Label',8*mm),pdfmetrics.stringWidth(info,'Body',6.5*mm))/mm
    left=center-(44+12+label_width)/2
    qr(target,left,footer_top,44)
    wording(action,left+56,footer_top+15,8,'Label')
    wording(info,left+56,footer_top+32,6.5,'Body',secondary)

poster.showPage()
poster.save()
writer=PdfWriter(clone_from=PdfReader(stage/'unboxed-product.pdf'))
writer.pages[0].mediabox=RectangleObject((0,0,*page))
writer.pages[0].cropbox=RectangleObject((0,0,*page))
writer.pages[0].trimbox=RectangleObject((bleed*mm,bleed*mm,(width+bleed)*mm,(height+bleed)*mm))
writer.pages[0].bleedbox=RectangleObject((0,0,*page))
# The optional printer file keeps its 3 mm bleed outside the trim box.
with (output/'rinspace-showcase-bleed.pdf').open('wb') as pdf:
    writer.write(pdf)

# The primary PDF itself is exactly 600 x 900 mm (2:3), including its MediaBox.
writer=PdfWriter(clone_from=PdfReader(stage/'unboxed-product.pdf'))
main=writer.pages[0]
offset=bleed*mm
main.add_transformation(Transformation().translate(-offset,-offset))
box=RectangleObject((0,0,width*mm,height*mm))
main.mediabox=box
main.cropbox=RectangleObject(box)
main.trimbox=RectangleObject(box)
main.bleedbox=RectangleObject(box)
for reference in main.get('/Annots',[]):
    annotation=reference.get_object()
    if '/Rect' in annotation:
        annotation[NameObject('/Rect')]=RectangleObject([float(value)-offset for value in annotation['/Rect']])
with (output/'rinspace-showcase-print.pdf').open('wb') as pdf:
    writer.write(pdf)

shutil.rmtree(stage)
if shutil.which("pdftoppm"):
    subprocess.run(["pdftoppm", "-scale-to", "2800", "-png", "-singlefile", str(output / "rinspace-showcase-print.pdf"), str(output / "rinspace-showcase-preview")], check=True)
    subprocess.run(["pdftoppm", "-r", "300", "-png", "-singlefile", str(output / "rinspace-showcase-print.pdf"), str(output / "rinspace-showcase-300dpi")], check=True)
