"""Integrity and targeted edge-case verification for this trusted authored dataset."""
import contextlib
import csv
import hashlib
import io
import json
import pathlib
import random
import ast

ROOT = pathlib.Path(__file__).resolve().parent
notes = [json.loads(line) for line in (ROOT/'notes.jsonl').read_text(encoding='utf-8').splitlines()]
records = [json.loads(line) for line in (ROOT/'conversations_all.jsonl').read_text(encoding='utf-8').splitlines()]
assert len(notes)==50 and len(records)==174
split_ids={}
split_groups={}
for split in ('train','validation','test'):
    rows=[json.loads(line) for line in (ROOT/f'{split}.jsonl').read_text(encoding='utf-8').splitlines()]
    assert all(r['split']==split for r in rows)
    split_ids[split]={r['id'] for r in rows}
    split_groups[split]={r['group_id'] for r in rows}
    assert len(split_ids[split])==len(rows)
for a,b in [('train','validation'),('train','test'),('validation','test')]:
    assert not split_ids[a]&split_ids[b]
    assert not split_groups[a]&split_groups[b]
assert set.union(*split_ids.values())=={r['id'] for r in records}
with (ROOT/'notes.csv').open(encoding='utf-8-sig',newline='') as handle:
    csv_rows=list(csv.DictReader(handle))
assert len(csv_rows)==len(notes)
for original, exported in zip(notes,csv_rows):
    assert original['code']==exported['code']
    assert original['tamil_summary']==exported['tamil_summary']

def environment(topic):
    code=next(n['code'] for n in notes if n['language']=='Python' and n['topic']==topic)
    ast.parse(code)
    namespace={}
    # Only execute trusted local authored examples. Do not reuse this with arbitrary uploaded code.
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(code,'<authored-example>','exec'),namespace)
    return namespace

checks=[]
def check(name, condition):
    assert condition, name
    checks.append({'name':name,'status':'passed'})

search=environment('Binary search with half-open bounds')['binary_search']
check('binary search empty',search([],1) is None)
check('binary search first',search([1,3,5],1)==0)
check('binary search last',search([1,3,5],5)==2)
check('binary search absent below',search([1,3,5],0) is None)
check('binary search absent between',search([1,3,5],4) is None)
check('binary search absent above',search([1,3,5],6) is None)
duplicate=[1,2,2,2,3]
check('binary search duplicate target',duplicate[search(duplicate,2)]==2)
linear=environment('Linear search and missing results')['find_index']
check('linear first duplicate',linear([5,5],5)==0)
check('linear absent',linear([1],2) is None)
balanced=environment('Stacks and balanced parentheses')['balanced']
for value,expected in [('',True),('()',True),('(()',False),('())',False),(')(',False),('a(b)c',True)]:
    check('parentheses '+repr(value),balanced(value)==expected)
bfs=environment('Queues and breadth-first traversal')['bfs']
check('BFS self-loop',bfs({'A':['A']},'A')==['A'])
check('BFS isolated start',bfs({},'A')==['A'])
check('BFS repeated neighbors',bfs({'A':['B','B'],'B':['A']},'A')==['A','B'])
sort=environment('Insertion sort and loop invariants')['insertion_sort']
rng=random.Random(1436)
for i in range(50):
    values=[rng.randrange(-5,6) for _ in range(rng.randrange(0,20))]
    check(f'insertion sort reference comparison {i}',sort(values.copy())==sorted(values))
factorial=environment('Recursion and factorial')['factorial']
check('factorial zero',factorial(0)==1)
check('factorial one',factorial(1)==1)
for invalid in (-1,2.5,True):
    try:
        factorial(invalid)
    except ValueError:
        check('factorial rejects '+repr(invalid),True)
    else:
        raise AssertionError('invalid factorial input accepted')
fib=environment('Memoization and repeated subproblems')['fib']
check('Fibonacci 1',fib(1)==1)
check('Fibonacci 2',fib(2)==1)
check('Fibonacci 20',fib(20)==6765)
parse=environment('Exception handling for numeric input')['parse_integer']
check('parse zero is valid',parse('0')==0)
check('parse negative',parse('-12')==-12)
check('parse empty',parse('') is None)
report={'status':'passed','checks_count':len(checks),'checks':checks,
        'integrity':['record counts','split union and disjointness','group disjointness','CSV code and Tamil round-trip'],
        'limits':'Only selected Python algorithms received edge-case tests; no claim of exhaustive testing.'}
(ROOT/'edge_case_report.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'integrity':'passed','edge_checks':len(checks)}))
