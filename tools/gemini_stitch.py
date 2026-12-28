import sys
from PIL import Image
D='/tmp/claude-tool-results/1f4ced3f-c000-559d-82f8-1d238e01a545/'
import glob
out=Image.new('RGB',(756,1344))
for i,k in enumerate(sys.argv[2:5]):
    im=Image.open(glob.glob(D+f'*{k}*')[0]).convert('RGB')
    out.paste(im.crop((0,0,756,448)),(0,448*i))
out.save(sys.argv[1],quality=95)
