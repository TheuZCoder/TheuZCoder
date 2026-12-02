import json, os, urllib.request
from datetime import datetime, timezone
from pathlib import Path

headers = {"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
repos = []
page = 1
while True:
    url = f"https://api.github.com/users/TheuZCoder/repos?type=owner&per_page=100&page={page}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        batch = json.load(response)
    repos.extend(r for r in batch if not r["private"] and not r["archived"])
    if len(batch) < 100:
        break
    page += 1
count = len(repos)
original = sum(not r["fork"] for r in repos)
forks = count - original
date = datetime.now(timezone.utc).strftime("%d/%m/%Y")
w = 0 if count == 0 else round(720 * original / count)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="190" viewBox="0 0 800 190">
<rect width="800" height="190" rx="12" fill="#101d2e"/>
<g font-family="Arial,sans-serif"><text x="40" y="34" fill="#a8bed6" font-size="15">REPOSITÓRIOS PÚBLICOS NÃO ARQUIVADOS</text>
<text x="40" y="82" fill="#7dd3fc" font-size="36" font-weight="bold">{count}</text><text x="130" y="80" fill="#e2e8f0" font-size="16">Total de repositórios</text>
<rect x="40" y="103" width="720" height="12" rx="6" fill="#475569"/><rect x="40" y="103" width="{w}" height="12" rx="6" fill="#38bdf8"/>
<text x="40" y="143" fill="#7dd3fc" font-size="15">{original} próprios</text><text x="240" y="143" fill="#cbd5e1" font-size="15">{forks} forks</text>
<text x="40" y="173" fill="#a8bed6" font-size="12">Atualizado em {date} UTC • Fonte: API oficial do GitHub</text></g></svg>'''
Path("assets/stats.svg").write_text(svg + "\n", encoding="utf-8")
