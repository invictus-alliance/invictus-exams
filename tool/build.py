import json, sys, os
src=open('tool_src.html',encoding='utf-8').read()
crest=open('assets/crest_b64.txt').read().strip()
W,H=open('assets/crest_dims.txt').read().split()
out=src.replace('__CREST_B64__',crest).replace('__CREST_SMALL_B64__',open('assets/crest_small_b64.txt').read().strip()).replace('__CREST_W__',W).replace('__CREST_H__',H)
if '__EXAM_TEMPLATE_JSON__' in out:
    tpl=open('exam_template.html',encoding='utf-8').read()
    lit=json.dumps(tpl,ensure_ascii=False).replace('</','<\\/').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
    out=out.replace('"__EXAM_TEMPLATE_JSON__"',lit)
out=out.replace('"__THEME_COVERS_JSON__"',open('illus/covers.json').read())
os.makedirs('dist',exist_ok=True)
open('dist/invictus_pdf_tool.html','w',encoding='utf-8').write(out)
print('built dist/invictus_pdf_tool.html', len(out))
