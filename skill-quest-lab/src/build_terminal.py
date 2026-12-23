"""Build the Imminence terminal edition: ../terminal.html (same data as index.html, new look)."""
import glob, base64, pathlib, sys
H = pathlib.Path(__file__).parent
d = ''.join(open(f).read() + '\n' for f in sorted(glob.glob(str(H / 'data/*.js'))))
ff = ''
for w, st in ((400, 'normal'), (700, 'normal'), (800, 'normal'), (400, 'italic')):
    b = base64.b64encode((H / f'fonts/jetbrains-mono-latin-{w}-{st}.woff2').read_bytes()).decode()
    ff += f'@font-face{{font-family:JBM;font-style:{st};font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b}) format("woff2")}}'
# 500 and 600 fall back to the nearest embedded weight
# usage: build_terminal.py [v2]  (v2 = violet guide look -> ../terminal-v2.html)
v = sys.argv[1] if len(sys.argv) > 1 else ''
shell, out = (('shell-terminal-v2.html', 'terminal-v2.html') if v == 'v2' else ('shell-terminal.html', 'terminal.html'))
s = (H / shell).read_text().replace('/*FONTS*/', ff).replace('/*DATA*/', d)
(H.parent / out).write_text(s)
print(len(s.encode()), 'bytes')
