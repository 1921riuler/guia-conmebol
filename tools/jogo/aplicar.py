"""Injeta jogo.js e jogo.css no index.html (entre os marcadores). Uso: python tools/jogo/aplicar.py"""
import re
from pathlib import Path
aqui = Path(__file__).parent; idx = aqui.parents[1] / 'index.html'
H = idx.read_text(encoding='utf8'); js = (aqui / 'jogo.js').read_text(encoding='utf8'); css = (aqui / 'jogo.css').read_text(encoding='utf8')
H, n1 = re.subn(r'<style id="f6-game">.*?</style>', lambda m: '<style id="f6-game">\n' + css + '</style>', H, count=1, flags=re.S)
H, n2 = re.subn(r'(/\*ELEfim\*/\n).*?(</script>)', lambda m: m.group(1) + '/*JOGO*/\n' + js + '/*JOGOfim*/\n' + m.group(2), H, count=1, flags=re.S)
assert n1 == 1 and n2 == 1, (n1, n2)
idx.write_text(H, encoding='utf8'); print('jogo aplicado (%d KB de código)' % ((len(js) + len(css)) // 1024))
