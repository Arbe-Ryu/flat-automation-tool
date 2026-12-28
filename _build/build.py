import sys; sys.path.insert(0,'/workspace/flat-tool/_build')
from lib import doc
for m in ['part1','part2','part3','part4','part5','part6','part7']: __import__(m)
doc.core_properties.title='도식화·작업지시서 자동화 툴 PRD v1.0'; doc.core_properties.author='Arbe'
doc.save('/workspace/flat-tool/PRD_도식화자동화툴_v1.docx'); print('saved')
