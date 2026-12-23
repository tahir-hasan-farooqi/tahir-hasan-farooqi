import json, urllib.request, re, pathlib
user="tahir-hasan-farooqi"
req=urllib.request.Request(f"https://api.github.com/users/{user}/repos?per_page=100&sort=updated",headers={"Accept":"application/vnd.github+json","User-Agent":"profile-updater"})
repos=json.load(urllib.request.urlopen(req))
skip={user, f"{user}.github.io"}
rows=[]
for r in repos:
    if r["name"] in skip or r["fork"] or r["private"]: continue
    rows.append(f"| [{r['name']}]({r['html_url']}) | {r['description'] or '—'} | ⭐ {r['stargazers_count']} | 🍴 {r['forks_count']} | {r['language'] or '—'} |")
section="| Project | Description | Stars | Forks | Language |\n|---|---|---|---|---|\n"+("\n".join(rows) if rows else "| _First tool shipping soon_ | CodonLab in progress | — | — | Python |")
p=pathlib.Path("README.md"); s=p.read_text()
s=re.sub(r"<!-- PROJECTS:START -->.*?<!-- PROJECTS:END -->", f"<!-- PROJECTS:START -->\n{section}\n<!-- PROJECTS:END -->", s, flags=re.S)
p.write_text(s)
