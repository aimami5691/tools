import re
s=open('train-ticket.html',encoding='utf-8').read()
kit = re.search(r'\n  <section class="kit">.*?</section>\n', s, re.S)
assert kit
s2 = s[:kit.start()] + s[kit.end():]
foot = '    <p><a href="https://litt.ly/lifenavigator" target="_blank" rel="noopener noreferrer">생활 정리 도구 더 보기</a></p>\n'
assert foot in s2
s2 = s2.replace(foot, '')
s2 = s2.replace('https://aimami5691.github.io/tools/train-ticket.html','https://aimami5691.github.io/tools/train-ticket-lite.html')
s2 = s2.replace('<meta name="description"','<meta name="robots" content="noindex,nofollow">\n<meta name="description"',1)
open('train-ticket-lite.html','w',encoding='utf-8').write(s2)
print('lite rebuilt', len(s2))
