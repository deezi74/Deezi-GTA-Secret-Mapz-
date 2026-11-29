#!/usr/bin/env python3
"""Writes a body-only copy of index.html (for hosts that wrap the page in their own <html>/<head>)."""
import re, sys, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(root, "index.html")).read()
head = re.search(r"<head>(.*)</head>", s, re.S).group(1)
head = re.sub(r'<meta charset[^>]*>\s*|<meta name="viewport"[^>]*>\s*', "", head)
body = re.search(r"<body>(.*)</body>", s, re.S).group(1)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, "preview.html")
open(out, "w").write(head.strip() + "\n" + body.strip() + "\n")
print("wrote", out)
