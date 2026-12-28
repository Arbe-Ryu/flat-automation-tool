import sys, importlib
from b_common import Doc
d = Doc(open('/workspace/flat-tool/PRD_도식화자동화툴_v2.md').read())
for m in sys.argv[1:]:
    importlib.import_module(m).apply(d)
open('/workspace/flat-tool/_v3_build/out.md','w').write(d.t)
print("OK", len(d.t))
