"""danbun_data.json 을 index.html 안의 내장 사본으로 복사한다.

데이터 파일 요청이 막히는 망에서도 앱이 명단·공휴일을 띄우기 위한 폴백이다.
danbun_data.json 을 고친 뒤 커밋 전에 반드시 실행할 것.
"""
import io, json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
data = json.loads(io.open(root / 'danbun_data.json', encoding='utf-8').read())
html = io.open(root / 'index.html', encoding='utf-8', newline='').read()

block = '<script id="embeddedData" type="application/json">\n%s\n</script>' % json.dumps(
    data, ensure_ascii=False, separators=(',', ':'))
pattern = re.compile(r'<script id="embeddedData" type="application/json">.*?</script>', re.S)
if not pattern.search(html):
    print('embeddedData 블록이 없다', file=sys.stderr)
    sys.exit(1)
new = pattern.sub(lambda m: block, html, count=1)
if new == html:
    print('이미 최신')
else:
    io.open(root / 'index.html', 'w', encoding='utf-8', newline='').write(new)
    print('내장 사본 갱신 완료')
