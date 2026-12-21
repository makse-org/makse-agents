import tempfile, subprocess, os, shutil,sys
from pathlib import Path
src=Path(__file__).resolve().parent/'git-foundations'
with tempfile.TemporaryDirectory() as d:
 os.chdir(d)
 def g(*args):subprocess.run(['git',*args],check=True,capture_output=True)
 g('init','--bare','-b','main','remote')
 shutil.copytree(src,'work')
 os.chdir('work')
 sys.path.insert(0,os.getcwd())
 import verify as v
 def put(n,s):Path(n).write_text(s)
 def commit(*files,msg='docs: exercise'):
  g('add',*files);g('commit','-m',msg)
 g('init','-b','main');g('config','user.name','Alias');g('config','user.email','example'+'@example.invalid');g('remote','add','origin','../remote')
 commit('.');g('push','-u','origin','main')
 subprocess.run([sys.executable,'verify.py','--env'],check=True)
 commit('env-check.txt');os.mkdir('notes');put('notes/day1.md','one\ntwo\nthree\n');commit('notes/day1.md',msg='docs: add day 1 goal')
 put('a.txt','a');put('b.txt','b');g('add','a.txt')
 subprocess.run([sys.executable,'verify.py','--stage'],check=True)
 commit('a.txt')
 put('notes/log-audit.md',v.git('rev-list','--max-parents=0','main')[:7]+'\nAlias');commit('notes/log-audit.md')
 put('notes/day1.md','one\ntwo\nthree\nfour\n');put('notes/diff.md','+four');commit('notes');g('push','origin','main')
 g('switch','-c','feat/profile-bio');put('notes/bio.md','Practice');commit('notes')
 assert v.check(True,{})==[True]*8+[False,False],v.check(True,{})
 g('push','origin','feat/profile-bio');g('checkout','--detach')
 repo={'full_name':'user/makse-git-sandbox'}
 pr={'head':{'ref':'feat/profile-bio','sha':v.git('rev-parse','HEAD'),'repo':repo},'state':'open','base':{'ref':'main'},'body':'## Context\nGoal\n## Change\nBio\n## Verification\nVerified locally'}
 ev={'repository':repo,'pull_request':pr}
 assert all(v.check(True,ev)),v.check(True,ev)
 assert not all(v.check(False,ev))
 pr['body']=v.read('.github/PULL_REQUEST_TEMPLATE.md')
 assert not v.check(True,ev)[9]
 print('Git integration PASS, simulated profile and PR event, real local bare remote')
