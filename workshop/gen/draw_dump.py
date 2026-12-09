import sys,json
g={'__name__':'draw_dump'}; exec(open(sys.argv[1],encoding='utf-8').read(),g)
json.dump([{'slug':s['slug'],'draw':s['draw']} for s in g['S']],open(sys.argv[2],'w',encoding='utf-8'))
