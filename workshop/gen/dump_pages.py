import sys, json
exec(open(sys.argv[1],encoding='utf-8').read())
json.dump([{k:s.get(k) for k in ('n','check','eli5','grown','blurb')} for s in S], open(sys.argv[2],'w'), ensure_ascii=False)
