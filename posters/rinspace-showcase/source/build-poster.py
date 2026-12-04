from pathlib import Path
import shutil
import subprocess
from urllib.parse import urlsplit

from fontTools import subset
from fontTools.ttLib import TTFont as OpenTypeFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
import qrcode
from reportlab.lib.colors import CMYKColor, HexColor, white
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

import argparse
import tempfile
parser = argparse.ArgumentParser(description='Build the Rinspace A2 writing, reading and sharing poster.')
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

panels = [
    ('表世界', '文章与书籍', 24, 145),
    ('里世界', '分享与交流', 224, 145),
    ('在线编辑器', '写作，与琳协作', 24, 340),
    ('PDF 阅读器', '阅读，与琳对话', 224, 340),
]
links = [('扫码体验','rinspace.com',site),('加入 QQ 群','群号 1060689666',qq)]
brand='芥子环'
slogan='一个环，两个世界。'
value='写作 · 阅读 · 分享'
agent_detail = '琳 · 修改正文并确认编译'
characters=brand+'Rinspace'+slogan+value+''.join(''.join(row[:2]) for row in panels)+agent_detail+''.join(''.join(row[:2]) for row in links)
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

width,height,bleed=420,594,3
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
poster.setSubject('芥子环产品展示海报：写作、阅读与分享，A2 竖版')

def x(mm_value): return (bleed+mm_value)*mm

def y(mm_value): return (height+bleed-mm_value)*mm

def wording(label,left,baseline,size,face,color=ink,limit=None):
    if limit is not None: assert pdfmetrics.stringWidth(label,face,size*mm)<=limit*mm,label
    poster.setFillColor(color)
    poster.setFont(face,size*mm)
    poster.drawString(x(left),y(baseline),label)

def picture(picture_input,left,top,w,h,mask=None):
    poster.drawImage(picture_input,x(left),y(top+h),w*mm,h*mm,mask=mask)

def product_screen(shot,left,top,w,h,crop_top=None,crop_box=None):
    assert shot.is_file(),shot
    i=Image.open(shot).convert('RGB')
    assert crop_top is None or crop_box is None
    if crop_box is not None:
        l,t,r,b=crop_box
        assert 0<=l<r<=i.width and 0<=t<b<=i.height,shot
        i=i.crop(crop_box)
    if crop_top is not None:
        crop_height=round(i.width*h/w)
        assert crop_top+crop_height<=i.height,shot
        i=i.crop((0,crop_top,i.width,crop_top+crop_height))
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
poster.rect(0,y(514),page[0],(514-125)*mm,stroke=0,fill=1)

picture(str(assets/'rinspace-mark.png'),21.4,16.8,20,20,mask='auto')
wording(brand,46,31.7,9.5,'Display')
wording('Rinspace',80,31.4,6.1,'Body',secondary)
wording(slogan,24,78,36,'Display',limit=372)
wording(value,25,105,8.4,'Body',secondary,limit=372)
# Four clearly separated areas: two worlds above, writing and reading below.
poster.setStrokeColor(outline)
poster.setLineWidth(0.3*mm)
poster.line(x(210),y(140),x(210),y(500))
poster.line(x(24),y(320),x(396),y(320))
for title,detail,left,baseline in panels:
    wording(title,left,baseline,9.2,'Label',white,limit=172)
    wording(detail,left,baseline+12,5.8,'Body',muted,limit=172)

phone_width=64
phone_height=phone_width*2400/1080
product_screen(assets/'outer-article.png',78,166,phone_width,phone_height)
product_screen(assets/'inner-photo.png',278,166,phone_width,109*phone_width/112,crop_top=80)
product_screen(assets/'inner-brand-thread.png',278,166+120*phone_width/112,phone_width,128.9*phone_width/112,crop_top=305)

# Preserve the entire real workbench, then enlarge its actual conversation.
product_screen(assets/'editor-with-lin.png',24,362,172,172*1400/3840)
wording(agent_detail,24,441,5.6,'Body',muted,limit=172)
agent_crop=(2958,726,3840,988)
product_screen(assets/'editor-with-lin.png',24,451,172,172*262/882,crop_box=agent_crop)
product_screen(assets/'reader-citation.png',278,362,phone_width,phone_width*2619/1179)
for left,(action,info,target) in zip((24,218),links):
    qr(target,left,530,50)
    wording(action,left+62,551,7.2,'Label')
    wording(info,left+62,568,5.8,'Body',secondary)

poster.showPage()
poster.save()
writer=PdfWriter(clone_from=PdfReader(stage/'unboxed-product.pdf'))
writer.pages[0].trimbox=RectangleObject((bleed*mm,bleed*mm,(width+bleed)*mm,(height+bleed)*mm))
writer.pages[0].bleedbox=RectangleObject((0,0,*page))
with (output/'rinspace-showcase-a2.pdf').open('wb') as pdf:
    writer.write(pdf)

shutil.rmtree(stage)
if shutil.which("pdftoppm"):
    subprocess.run(["pdftoppm", "-scale-to", "2200", "-png", "-singlefile", str(output / "rinspace-showcase-a2.pdf"), str(output / "rinspace-showcase-preview")], check=True)
