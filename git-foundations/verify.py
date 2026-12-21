"""Run from the root of a personal sandbox. No external packages."""
import json, os, re, subprocess, sys
from pathlib import Path
from urllib.request import urlopen

def git(*args):
    p = subprocess.run(['git',*args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    return p.stdout.decode('utf-8','replace').strip() if not p.returncode else ''

def read(name):
    p=Path(name)
    return p.read_text(encoding='utf-8-sig').strip() if p.is_file() else ''

def profile(owner):
    if not re.fullmatch('[A-Za-z0-9-]{1,39}',owner):
        return False
    try:
        with urlopen(f'https://api.github.com/repos/{owner}/{owner}/readme',timeout=8) as r:
            import base64
            raw=base64.b64decode(json.load(r)['content']).decode()
        return len(raw.strip())>150 and not re.search(r'@|gh[pousr]_|github_pat_|PRIVATE KEY|sk-[a-zA-Z0-9]{16}',raw)
    except Exception:
        return False

def complete(body):
    body=re.sub(r'<!--.*?-->','',body,flags=re.S)
    parts=re.split(r'(?m)^## +',body.replace('\r',''))[1:]
    return [p.partition('\n')[0].strip() for p in parts]==['Context','Change','Verification'] and all(p.partition('\n')[2].strip() for p in parts)

def check(profile_ok,event):
    main='refs/remotes/origin/main' if git('rev-parse','--verify','refs/remotes/origin/main') else 'main'
    root=git('rev-list','--max-parents=0',main).splitlines()[0]
    def at(path):
        return git('show',main+':'+path)
    history=git('rev-list','--reverse',main).splitlines()
    def touches(c):
        return git('diff-tree','--no-commit-id','--name-only','-r',c).splitlines()
    logged=at('notes/log-audit.md').splitlines()
    stage=any(touches(c)==['a.txt'] and not git('show',c+':b.txt') for c in history[1:])
    day=any(git('log','-1','--format=%s',c)=='docs: add day 1 goal' and
            len([x for x in git('show',c+':notes/day1.md').splitlines() if x.strip()])==3
            and 'notes/day1.md' in touches(c) for c in history)
    audit=at('notes/diff.md').splitlines()
    changes=git('log','-p','--format=',main,'--','notes/day1.md').splitlines()
    diff=any(x.startswith('+') and len(x)>1 and not x.startswith('+++') and x in changes and x[1:] in at('notes/day1.md').splitlines() and x[1:] not in at('notes/day1.md').splitlines()[:3] for x in audit)
    branch='feat/profile-bio'
    pr=event.get('pull_request',{})
    tip=git('rev-parse','HEAD')
    remote=git('rev-parse','--verify','refs/remotes/origin/'+branch)
    local=git('branch','--show-current')==branch
    same=pr.get('head',{}).get('repo',{}).get('full_name')==event.get('repository',{}).get('full_name')
    feature=(local or (pr.get('head',{}).get('ref')==branch and same) or os.getenv('GITHUB_REF')=='refs/heads/'+branch)
    return [
        profile_ok,
        all(at(x) for x in ['README.md','.gitignore','LICENSE']) and 'MIT License' in at('LICENSE') and 'Permission is hereby granted' in at('LICENSE'),
        bool(re.fullmatch(r'git version [\w.\-]+',at('env-check.txt'))),
        day, stage,
        logged==[root[:7],git('show','-s','--format=%an',root)],
        diff,
        feature and bool(git('rev-list','--max-count=1',main+'..HEAD')) and bool(git('diff','--name-only',main+'...HEAD','--','notes/bio.md')),
        feature and remote==tip,
        pr.get('state')=='open' and pr.get('base',{}).get('ref')=='main' and pr.get('head',{}).get('ref')==branch and same and pr.get('head',{}).get('sha')==tip and complete(pr.get('body') or '')
    ]

if __name__=='__main__':
    if '--env' in sys.argv:
        if not all([git('config','user.name'),git('config','user.email'),git('remote','get-url','origin')]):
            sys.exit('Configure your Git alias, no-reply email and origin first.')
        Path('env-check.txt').write_text(git('--version')+'\n',encoding='utf-8')
        sys.exit()
    if '--stage' in sys.argv:
        ok=git('diff','--cached','--name-only')=='a.txt' and any(x in ('?? b.txt',' M b.txt','M b.txt') for x in git('status','--porcelain','--','b.txt').splitlines())
        sys.exit(0 if ok else 'Stage only a.txt and leave b.txt untracked or modified.')
    event=json.loads(read(os.environ['GITHUB_EVENT_PATH'])) if os.getenv('GITHUB_EVENT_PATH') else {}
    owner=os.getenv('GITHUB_REPOSITORY_OWNER') or (sys.argv[1] if len(sys.argv)>1 else '')
    checks=check(profile(owner),event)
    names=['Public profile or API access (manual privacy review required)','Main files and MIT notice','Git version only','Day 1 commit','Isolated a.txt commit','Root audit','Added fourth line in diff','Feature bio ahead of main','Remote branch matches HEAD','Open PR and three sections']
    report='## MakSe Git Foundations\n\n'+'\n'.join(f'- [{ "x" if ok else " " }] {i:02} {name}' for i,(ok,name) in enumerate(zip(checks,names),1))
    print(report)
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a',encoding='utf8') as f:
            f.write(report+'\n')
    if 'pull_request' in event and not all(checks):
        sys.exit('Complete unchecked items. Retry if the profile API was unavailable.')
