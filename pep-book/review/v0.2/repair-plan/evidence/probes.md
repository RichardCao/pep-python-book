# 第二轮追加实验：从刊载稿提取片段

这些命令对应同目录下的 G1-11.log 至 G1-46.log，各自在新进程中运行。工作区环境见 G3/environment.log，3.11 需带 tkinter，PY314T 为自由线程解释器绝对路径，PATH 上有 uv 0.14.0。PEP_INDEX 指向本轮官方 peps.json 的本地副本（摘要见环境日志）；使用新快照需复核状态及日期。只对已检查且可信的本地稿件执行这些命令。

```bash
set -eo pipefail
PLAN=pep-book/review/v0.2/repair-plan
export PYTHONPATH="$PLAN:$PLAN/../chapter-audit"
export PY314T PEP_INDEX
```

G1-01.log 内附命令，另外两组见 check_opening.py 和 check_protocols.py。G1-25-sample.log 是从一次 audit.py 输出保留的原始计时，按每组三次排序取第二个。复跑只比较构建标志、进程状态和工作总量，不要求用时相同。

## G1-11

```bash
.venv-3.11/bin/python -B - <<'PY'
from check_articles import article, ARTICLES
from counterexamples import snippet, example
from types import SimpleNamespace
from datetime import date
from inspect import signature
from textwrap import indent
import io, sys
print(sys.version)
def raises(error, call):
    try: call()
    except error: return
    raise AssertionError(error)
for span in [(4,6),(9,11),(24,26),(31,34),(37,40)]:
    scope=article(11, span, synchronized=lambda lock: lambda func:func, lock=object())
    assert isinstance(scope.get("foo",scope.get("build")),classmethod)
for span in [(57,58),(61,63)]:
    raises(SyntaxError,lambda:article(11,span))
wrapper=article(11,(75,82))["run"]
assert wrapper()=="ok" and wrapper.__name__=="wrapper"
for span in [(88,90),(93,93)]:
    article(11,span,retry=lambda times: lambda func:func, fetch=lambda:None)
failure=snippet(11,6).replace("[False, True]","[False, False]")
raises(TimeoutError,lambda:exec(failure,{}))
print("W011 candidates SyntaxError; C11 second timeout propagated")
scope=dict(value=42,date=date(2015,8,1),name="Fred",user=SimpleNamespace(name="Ada"),items=[2],total=10,count=4)
for span in [(17,18),(20,20),(22,22),(25,25),(29,31),(44,45),(58,60),(63,64),(68,68),(73,73),(76,76)]:
    current=article(12,span,msg=("a","b"),**scope)
    if "text" in current: print(current["text"])
raises(TypeError,lambda:article(12,(18,18),msg=(1,2)))
assert eval(snippet(12,1),scope)==eval(snippet(12,2),scope)
assert eval(snippet(12,7).splitlines()[-1],dict(value=3.14159,width=6,precision=2))=="  3.14"
print("tuple fails unless wrapped; width=6 OK")
for span in [(45,49),(51,52)]:
    chunks=[]
    assert article(13,span,file=io.StringIO("input"),process=chunks.append)["chunk"]==""
    assert chunks==["input"]
for span in [(56,60),(64,68)]:
    assert article(13,span,items=[0,None,1],normalize=lambda item:item)["filtered"]==[0,1]
for span in [(14,14),(37,37)]:
    raises(SyntaxError,lambda:article(13,span))
for line in (39,41):
    assert article(13,(line,line),**{"x":42,"f":int})["y"]==42
for line in (72,75):
    print("x after",article(13,(line,line),**{"x":42})["x"])
source=snippet(13,13).replace('[" a ", " "]','[]')
exec(source,dict(word="old"))
raises(NameError,lambda:exec(source,{}))
raises(SyntaxError,lambda:compile('[raw for raw in (items := values)]','','exec'))
for span in ((4,5),(16,17),(76,77)):
    values=article(14,span)
    print(signature(next(value for value in values.values() if callable(value))))
for line in (26,53):
    raises(TypeError,lambda:article(14,(line,line)))
article(14,(31,32),(34,34))
raises(TypeError,lambda:article(14,(36,37),(34,34)))
article(14,(40,41),(43,43))
classes=article(14,(59,64))
raises(TypeError,lambda:classes["Sub"]().meth(arg=12))
raises(TypeError,lambda:article(14,(69,71))["Base"]().meth(arg=12))
exec(snippet(14,7).replace("label(name,","label(title,").replace("return name,","return title,"))
print("len/range keyword, renamed keyword and subclass mismatch: TypeError")
point=SimpleNamespace
class Point:
    __match_args__=("x","y")
    def __init__(self,first,last):
        self.x,self.y=first,last
lines=next(ARTICLES.glob('015-*')).read_text().splitlines()
for start,hit,miss in [(34,None,None),(38,0,2),(40,"quit",None),(43,"red","blue"),(47,(1,2),"ab"),(49,[1],b"a"),(55,dict(name="Ada",age=18,id=1),{}),(59,Point(2,3),None),(62,Point(2,3),None),(65,Point(2,2),Point(2,3))]:
    scope={"Color":point(RED="red"),"Point":Point}
    exec("def probe(value):\n    match value:\n"+indent("\n".join(lines[start-1:start+1]).replace("...","return True"),"        "),scope)
    assert scope["probe"](hit)
    if start!=34: assert not scope["probe"](miss)
    print("W015 case",start,"OK")
PY
```

## G1-16

```bash
.venv-3.11/bin/python -B - <<'PY'
from check_articles import article
from counterexamples import example, snippet
import sys, importlib, importlib.util, importlib.abc
from types import ModuleType
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import chdir
from unittest.mock import patch
print(sys.version)
try: article(16,(29,32))
except ExceptionGroup as group: assert len(group.exceptions)==2
else: raise AssertionError
article(16,(37,45))
article(16,(50,56))
try: article(16,(61,66))
except SyntaxError as error: print(error)
else: raise AssertionError
exec(snippet(16,4).replace("OSError","ValueError"))
events=[]
class Probe(ModuleType):
    def __setattr__(self,name,value):
        if name=="__spec__":
            events.append(("spec", self.__name__ in sys.modules))
        super().__setattr__(name,value)
class Loader(importlib.abc.Loader):
    def create_module(self,spec):
        return Probe(spec.name)
    def exec_module(self,module):
        events.append(("execute",sys.modules.get(module.__name__) is module))
        module.answer=42
class Finder(importlib.abc.MetaPathFinder):
    def find_spec(self,fullname,path,target=None):
        if fullname=="foo":
            return importlib.util.spec_from_loader(fullname,Loader())
for number in (17,18):
    with patch.object(sys,"meta_path",sys.meta_path.copy()),patch.dict(sys.modules):
        finder=Finder()
        if number==17: article(17,(25,26),my_finder=finder)
        else: example(17,1,finder=finder)
        article(18,(31,31))
        assert example(18,3)["foo"].answer==42
        print(events)
        assert events[-2:]==[("spec",False),("execute",True)]
article(18,(19,20),(22,27))
example(18,1)
print("Tk imports OK")
with TemporaryDirectory() as folder,chdir(folder),patch.dict(sys.modules),patch.object(sys,"path",sys.path.copy()):
    Path("root/sub").mkdir(parents=True)
    Path("root/sub/helpers.py").write_text("normalize = str")
    Path("root/core.py").write_text("registry = {}")
    sys.path.insert(0,folder)
    assert article(18,(37,38),__package__="root.sub")["normalize"] is str
    assert example(18,4,__package__="root.sub")["registry"]=={}
    for number,name in enumerate(("alpha","beta","gamma"),1):
        path=Path(f"project{number}/acme/plugins")
        path.mkdir(parents=True)
        (path/(name+".py")).touch()
    sys.path[:0]=["project1","project2"]
    article(19,(30,31))
    assert len(example(19,2)["acme"].plugins.__path__)==2
    article(19,(43,46))
    assert len(sys.modules["acme.plugins"].__path__)==3
    print("relative names OK; namespace 2 -> 3")
    article(19,(15,16),__name__="acme",__path__=["project1/acme"])
scope=article(20,(15,19),(36,38),(50,50))
assert scope["spec"].submodule_search_locations is not None
assert sys.__spec__.submodule_search_locations is None
print("json package vs sys OK")
PY
```

## G1-21

```bash
.venv-3.11/bin/python -B - <<'PY'
import asyncio, threading, gc, warnings, sys
from check_articles import article
from counterexamples import example
from contextlib import asynccontextmanager, aclosing
from types import SimpleNamespace
print(sys.version)
for sample in ('AA','A汉','汉字','A😀','😀A','e\u0301'):
    print(sample,len(sample),len(sample.encode()),sys.getsizeof(sample))
answer=article(22,(19,20),(27,29))
asyncio.run(answer['main']())
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    answer["answer"]().close()
    gc.collect()
    assert not caught
    answer["answer"]()
    gc.collect()
    assert len(caught)==1 and caught[0].category is RuntimeWarning
    print(caught[0].message)
producer=article(23,(24,35),(38,40),(59,62),(71,73),(77,78))
events=[]
@asynccontextmanager
async def transaction():
    events.append("enter")
    try:
        yield
    finally:
        events.append("exit")
async def check():
    assert [value async for value in producer['Ticker'](3)]==[0,1,2]
    assert await producer["collect"]()==[1,3]
    connection=SimpleNamespace(transaction=transaction,cursor=lambda:producer["ticker"](3))
    async with aclosing(producer['rows'](connection)) as stream:
        pending=stream.__anext__()
        assert not events
        assert await pending==0 and events==['enter']
    assert events==['enter','exit']
    print(events)
    for handle in (example(24,1)["handle"],article(24,(23,29))["handle"]):
        await asyncio.gather(handle("A"),handle("B"))
asyncio.run(check())
scope=article(24,(34,35),(37,37),(39,39),(41,41),(46,46),(54,55))
locale=scope["locale"]
assert scope["ctx"].run(locale.get)=='zh-CN' and locale.get("en-US")=="en-US"
print("locale",locale.get(),locale.get("en-US"))
PY
```

## G1-26

```bash
.venv-3.11/bin/python -B - <<'PY'
from check_articles import article
from counterexamples import example
from types import SimpleNamespace
import ast
def reject(error,call,*args):
    try:
        call(*args)
    except error as exc:
        print(type(exc).__name__,exc)
    else:
        raise AssertionError(error)
for first in (article(26,(28,31))["first"],example(26,7)["first"]):
    reject(IndexError,first,[])
assert article(26,(4,6))['add']('a','b')=='ab'
scope=article(27,(36,38),(52,55))
reject(UnboundLocalError,scope["f"])
ship=scope['Starship']()
article(27,(58,58),ship=ship)
assert ship.stats is not scope['Starship'].stats
article(27,(65,66))['f']()
reject(NameError,article,27,(62,62))
scope=article(28,(18,19),(21,23),(26,31),Resource=type('Resource',(),{}))
scope["shutdown"](scope["Connection"]())
checked=article(28,(49,53),(55,55),(59,60),obj=scope["Connection"]())
assert isinstance(checked['obj'],checked['SupportsClose'])
article(29,(32,33))
reject(TypeError,article,29,(37,37))
scope=article(30,(20,23),(31,32),(44,46),(50,53),(56,57))
reject(TypeError,isinstance,scope['m'],scope['Movie'])
print('runtime accepts missing required name:',scope['MoviePatch']())
PY
```

## G1-31

```bash
.venv-3.11/bin/python -B - <<'PY'
from check_articles import article
from counterexamples import example,snippet
import typing,inspect
article(31,(21,21),(23,23),(25,25),(27,27),(30,30),(32,32),typing=typing)
for value in (1,[]):
    try:
        print(value,isinstance(value,int|list[str]))
    except TypeError as error:
        print(value,error)
class Scale:
    def __call__(self, value):
        return value * 2
params=article(32,(5,6),(22,26),(28,29),(33,40),(52,60))
for decorator in ("add_logging","trace"):
    assert params[decorator](Scale())(3)==6
print("wrapper test")
for source in (snippet(32,6),snippet(32,6).replace("@wraps(func)","")):
    scope={}
    exec(source,scope)
    wrapped=scope['trace'](scope['format_pep'])
    print(wrapped.__name__,inspect.signature(wrapped))
article(33,(25,28))
shapes=article(34,(29,29),(55,58))
first=shapes["Shape"]()
second=shapes["Shape"]()
first.scale=second.scale=1
assert first.same_scale(second)
print("equal scale",first.same_scale(second))
PY
```

## G1-36

```bash
.venv-3.11/bin/python -B - <<'PY'
import os
from check_articles import ARTICLES
from packaging.version import Version
from packaging.requirements import Requirement
from packaging.markers import Marker,InvalidMarker
from packaging.specifiers import SpecifierSet
from packaging.utils import parse_wheel_filename
from packaging.tags import sys_tags
from pathlib import Path
import tomllib,sys,subprocess,tempfile
def part(unit,start,end):
    return "\n".join(next(ARTICLES.glob(f"{unit:03}-*")).read_text().splitlines()[start-1:end])
for binary in (sys.executable,os.environ["PY314T"]):
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run([binary,"-m","venv","--without-pip",folder],check=True)
        for flags in ([],["-S"]):
            result=subprocess.check_output([folder+"/bin/python",*flags,"-c","import sys;print(sys.version.split()[0],sys.prefix != sys.base_prefix)"],text=True)
            print(flags,result.strip())
            assert result.strip().endswith(str(not flags or "3.14" in result))
for tags in ("py3-none-any","cp312-cp312-win_amd64"):
    print(tags,bool(set(sys_tags()) & parse_wheel_filename("demo_pkg-0.1.0-"+tags+".whl")[-1]))
assert "1.10"<"1.2" and Version("1.10")>Version("1.2")
for spec in ("~=1.4","~=1.4.5"):
    print(spec,list(SpecifierSet(spec).filter(["1.4","1.4.5","1.5","2.0"])))
for line in (4,36,44,57,58,59):
    print(Requirement(part(38,line,line)))
try:
    Marker("unknown_name=='x'")
except InvalidMarker:
    print("invalid marker rejected")
else:
    raise AssertionError
for unit,ranges in [(39,[(8,9),(16,18),(42,44),(46,48)]),(40,[(13,20),(25,38),(43,45),(50,54),(56,58),(62,63),(65,67)])]:
    for start,end in ranges:
        print(unit,start,tomllib.loads(part(unit,start,end)).keys())
try:
    tomllib.loads(part(40,13,20)+"\n"+part(40,25,38))
except tomllib.TOMLDecodeError as error:
    print(error)
else:
    raise AssertionError
PY
```

## G1-41

```bash
.venv-3.11/bin/python -B - <<'PY'
from check_articles import ARTICLES
from counterexamples import example
import tomllib,runpy,sys,inspect,subprocess,tempfile,pathlib
def part(unit,start,end):
    return "\n".join(next(ARTICLES.glob(f"{unit:03}-*")).read_text().splitlines()[start-1:end])
scope={}
exec(part(41,19,24),scope)
for name in ('build_editable','get_requires_for_build_editable','prepare_metadata_for_build_editable'):
    print(name,inspect.signature(scope[name]))
print(example(42,1)['sysconfig'].get_path("stdlib"))
parse=runpy.run_path("pep-book/examples/inline_script_metadata_example.py")['read_script_metadata']
block=part(43,11,17)
old="\n".join("    "+line for line in block.splitlines())
print("indented",parse(old),"published",parse(block))
assert parse(old) is None and parse(block)["dependencies"]==["requests<3","rich"]
try:
    parse(block+"\n\n"+block)
except ValueError as exc:
    print(exc)
else:
    raise AssertionError
from counterexamples import snippet
with tempfile.TemporaryDirectory() as work:
    target=pathlib.Path(work)/"report.py"
    target.write_text(snippet(43,2))
    result=subprocess.run(["uv","run","--offline","--no-index","--no-cache","--find-links",work,"--python",sys.executable,str(target)],capture_output=True,text=True,cwd=work)
    print(result.returncode,result.stderr)
    assert result.returncode and "packaging" in result.stderr
print(tomllib.loads(part(44,11,19)))
print(tomllib.loads(part(44,38,42)))
for votes in [3,4]:
    print(votes,votes*2>5,votes*3>=2*5)
assert part(45,29,33).count("Resolution")==1
PY
```

## G1-46

```bash
.venv-3.11/bin/python -B - <<'PY'
import os
import json,sys
from pathlib import Path
from check_articles import ARTICLES,article
from string import Template
from itertools import product
data=json.loads(Path(os.environ["PEP_INDEX"]).read_text())
for num in (602,604,673,695,204,211,215,224,292,465,209,216,228,266):
    record=data[str(num)]
    print(num,record["title"],record["status"],record.get("python_version"),record.get("superseded_by"))
for unit,lines in [(47,[7,8,9]),(50,[23])]:
    source=next(ARTICLES.glob(f"{unit:03}-*")).read_text().splitlines()
    for number in lines:
        try:
            compile(source[number-1],"<history>","exec")
        except SyntaxError:
            print("historical syntax rejected",unit,number)
        else:
            raise AssertionError
scope=article(50,(29,31))
assert not hasattr(scope['C'],"__doc_a__")
print("no __doc_a__")
message=Template("$name: $number")
print(message.safe_substitute(name="<tag>"),message.substitute(name="Ada",number=format(7,"03d")))
try:
    message.substitute(name="Ada")
except KeyError as error:
    print(error)
rows,cols=[1,2],["a","b"]
print(list(product(rows,cols)))
try:
    rows@cols
except TypeError as error:
    print(error)
else:
    raise AssertionError
PY
```
