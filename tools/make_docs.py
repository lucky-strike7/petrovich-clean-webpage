# Юридические страницы /privacy/ и /consent/: текст в _src/privacy-content.html и _src/consent-content.html,
# шапка, контакты и подвал с реквизитами — общие, как на «О студии» и «Ценах».
from pathlib import Path
import html
import re

from v2parts import Page, SITE
from make_info_page import build_info_page

SURNAME = 'Пе́трович'
DESCRIPTIONS = {
    'privacy': f'Как студия братьев {SURNAME} обрабатывает персональные данные: что собираем, зачем, сколько храним и как отозвать согласие.',
    'consent': f'Согласие на обработку номера телефона, оставленного в форме обратного звонка на сайте студии братьев {SURNAME}.',
}

for slug, description in DESCRIPTIONS.items():
    body = (Path(SITE) / f'_src/{slug}-content.html').read_text(encoding='utf-8')
    title = html.unescape(re.search(r'<h1 class="doc__title">(.*?)</h1>', body).group(1)).replace(' ', ' ')
    build_info_page(Page(B='../', W='../works/'), slug, body, f'{title} | студия братьев {SURNAME}', description, page_css=False)
