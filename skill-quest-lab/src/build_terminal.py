"""Build the Imminence terminal edition: ../terminal.html (same data as index.html, new look)."""
import glob, base64, pathlib
H = pathlib.Path(__file__).parent
d = ''.join(open(f).read() + '\n' for f in sorted(glob.glob(str(H / 'data/*.js'))))
ff = ''
for w, st in ((400, 'normal'), (700, 'normal'), (800, 'normal'), (400, 'italic')):
    b = base64.b64encode((H / f'fonts/jetbrains-mono-latin-{w}-{st}.woff2').read_bytes()).decode()
    ff += f'@font-face{{font-family:JBM;font-style:{st};font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b}) format("woff2")}}'
# 500 and 600 fall back to the nearest embedded weight
s = (H / 'shell-terminal.html').read_text().replace('/*FONTS*/', ff).replace('/*DATA*/', d)
(H.parent / 'terminal.html').write_text(s)
print(len(s.encode()), 'bytes')
