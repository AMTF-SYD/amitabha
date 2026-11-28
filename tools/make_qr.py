#!/usr/bin/env python3
"""用收款链接生成二维码，输出到 assets/donate-qr.svg
用法:  pip install segno
       python3 tools/make_qr.py "https://你的收款链接或支付内容"
注意：也可以直接把银行/微信/支付宝导出的官方收款码图片放到 assets/ 下替换。"""
import sys, segno
if len(sys.argv) < 2: sys.exit(__doc__)
segno.make(sys.argv[1], error='m').save("assets/donate-qr.svg", scale=8, border=2, dark="#1F2421")
print("已生成 assets/donate-qr.svg")
