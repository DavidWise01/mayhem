exec(open('/home/claude/mayhem/noble_pages.py',encoding='utf-8').read())
INK = INK.replace("glow:['#241052','#6a3ab8'],crystal:['#93b5a3','#f0f8ea']};","glow:['#241052','#6a3ab8'],crystal:['#93b5a3','#f0f8ea'],agar:['#c98a1a','#ffe39a'],felt:['#0c4a30','#2f9a5a']};")
INK = INK.replace("} else if(mode==='glow'){", "} else if(mode==='agar'){ g.globalAlpha=.22; for(let i=0;i<26;i++){ const x=(i*173.3)%k2.w, y=(i*97.1)%k2.h, r=8+(i%5)*9; g.strokeStyle=['#8a4a0a','#b5321a','#5a7a1a'][i%3]; g.lineWidth=2; g.beginPath(); g.arc(x,y,r,0,7); g.stroke(); g.beginPath(); g.arc(x,y,r*.45,0,7); g.stroke(); } } else if(mode==='felt'){ g.globalAlpha=.16; g.strokeStyle='#bfe8a0'; g.lineWidth=1; for(let x=0;x<k2.w;x+=38){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,k2.h); g.stroke(); } for(let y=0;y<k2.h;y+=38){ g.beginPath(); g.moveTo(0,y); g.lineTo(k2.w,y); g.stroke(); } } else if(mode==='glow'){")
S = []
SLOTS = list(range(1,14))
RED='#e8402a'; BLU='#2a6ae8'; GOLD='#ffc83a'; NE='#ff5a2a'
def T(m): return ('#3a1a00','#b5321a') if m=='agar' else ('#fff2c0','#ffe08a')
FORM={1:'.',2:'|',3:'.|',4:'||',5:'.||',6:'|||',7:'.|||',8:'||||',9:'.||||',10:'..|...|.',11:'..||...|',12:'||||||',13:'.||||||'}
STK = r"""const STK=(g,cam,x,y,s,col,w=.13,z0=0)=>{ let z=z0; for(const c of s){ const h=c==='.'?.14:.30; slab(g,cam,x-w,x+w,y-w,y+w,z,z+h-.02,c==='.'?col:col,.95); if(c==='|') line(g,[cam([x-w,y-w,z+h/2]),cam([x+w,y-w,z+h/2])],'#2a1a0e',1.5,.6); z+=h; } return z; };
  const BRD=(g,cam,n,sz,c1,c2,cx=0,cy=0)=>{ for(let i=0;i<n;i++) for(let j=0;j<n;j++){ const x=cx+(i-n/2)*sz, y=cy+(j-n/2)*sz; fill(g,[cam([x,y,0]),cam([x+sz,y,0]),cam([x+sz,y+sz,0]),cam([x,y+sz,0])],(i+j)%2?c1:c2,.85); } };
  const DEP=(cam,x,y)=>cam([x,y,0])[2];
  """
def D(mode, body, yaw='t*.3', pitch='.5'):
    a,b=T(mode)
    return (r"""let t=0; """+body[0]+r"""
  return k2=>{ t+=.004; this.f++; """+HEAD(mode)+STK+r""" const cam=Vz(k2,"""+yaw+","+pitch+r""",10,__Z__); const A='"""+a+"', B='"+b+"';"+body[1]+" };")

sp(n='01', slot=1, when=2026, who='weight 1 · the notation', mode='agar', slug='dot-and-bar', name='Dot and Bar: ..||...| Weighs 11', check='R.checkNotation()', zoom=1.4,
   blurb="A dot is one unit, a bar is two. Your \"..||...|\" is 8 marks (5 dots, 3 bars) and weighs 5 + 6 = 11: eight marks is neon's closed outer shell, but weight 11 is sodium. \"..|...|.\" (6 dots, 2 bars) is both: 8 marks and weight 10.",
   eli5="In this game a dot means one soldier and a bar means two soldiers squeezed together. So to count an army you count the dots, then count each bar twice. Your army \"..||...|\" has 8 pieces, and 8 is exactly how many electrons sit in neon's outside shell, so that part is neon! But when you add up the soldiers you get 11, and 11 is sodium, neon's next-door neighbour. Change one bar into a dot and you have 6 dots and 2 bars: still 8 pieces, but now 10 soldiers, so it's neon both ways. The page stacks both armies as towers and adds them up.",
   grown="Weight w(s) = #(.) + 2·#(|). \"..||...|\": 5 dots, 3 bars, 8 marks, w = 11. Neon (Z = 10): 1s² 2s² 2p⁶, outer shell of 8; a string with 8 marks and weight 10 needs 6 dots and 2 bars, e.g. \"..|...|.\". Reading a bar as 1 makes \"..||...|\" weigh 8 and is caught. The drawing builds both strings as 3D towers with a running total beside each mark.",
   draw=D('agar',["",r"""
    BRD(g,cam,6,.5,'#e0b060','#f0cc80'); const s1='..||...|', s2='..|...|.'; STK(g,cam,-.6,0,s1,'"""+RED+r"""',.18); STK(g,cam,.6,0,s2,'"""+NE+r"""',.18);
    let z=0,v=0; for(const c of s1){ const h=c==='.'?.14:.30; z+=h; v+=c==='.'?1:2; mono(g,String(v),cam([-1.0,0,z-.08]),A,13); }
    txt(g,'"..||...|" · 8 marks · weighs 11',[k2.w*.07,k2.h*.12],A,21); mono(g,'red: yours (8 marks = neon\'s octet, weight 11 = sodium) · orange: "..|...|." = 8 and 10',[k2.w*.07,k2.h*.19],B,14);
    return 'two towers of marks on a board: your ..||...| (red) counted up to 11, and ..|...|. (orange) which is 8 marks and weighs 10'; """]))

sp(n='02', slot=2, when=2026, who='weight 2 · neon', mode='agar', slug='twenty-eight-neons', name='Neon: 28 Stacks That Are Closed', check='R.checkNeon()', zoom=1.35,
   blurb="A stack of 8 marks weighing 10 needs exactly 6 dots and 2 bars, in C(8,2) = 28 orders. Every one is a \"neon\": the full octet carrying neon's 10. The game treats an 8-mark stack as closed: it neither attacks nor can be taken.",
   eli5="Neon is a 'noble' gas: its shell of 8 is full, so it never joins in fights with other atoms. In this game, a stack of exactly 8 pieces is the same: it's full, so nobody can capture it and it doesn't attack. How many ways can you make a neon stack that has 8 pieces and 10 soldiers? You need 6 dots and 2 bars, and the 2 bars can go in 28 different places. The page builds all 28 neon stacks glowing orange, like a neon sign.",
   grown="d + b = 8, d + 2b = 10 ⇒ b = 2, d = 6; arrangements C(8,2) = 28. A 7-mark 'shell' weighing 10 would need b = 3, d = 4: C(7,3) = 35, caught. House rule (stated here, as derived from \"..||...|\" = neon): an 8-mark stack is closed, like a noble gas. The drawing raises the 28 towers in a 4 × 7 block, each with its bars in a different place.",
   draw=D('agar',["const R28=[]; for(let i=0;i<8;i++) for(let j=i+1;j<8;j++){ let s=''; for(let k=0;k<8;k++) s+=(k===i||k===j)?'|':'.'; R28.push(s); }",r"""
    BRD(g,cam,8,.55,'#e0b060','#f0cc80'); const C=[]; R28.forEach((s,k)=>C.push([(k%7-3)*.55,(Math.floor(k/7)-1.5)*.7,s])); C.sort((a,b)=>DEP(cam,b[0],b[1])-DEP(cam,a[0],a[1]));
    g.shadowColor='"""+NE+r"""'; g.shadowBlur=10; for(const [x,y,s] of C) STK(g,cam,x,y,s,'"""+NE+r"""',.11); g.shadowBlur=0;
    txt(g,'28 neons: 6 dots + 2 bars = 8 marks, weight 10',[k2.w*.07,k2.h*.12],A,20); mono(g,'C(8,2) = 28 · an 8-mark stack is closed: it cannot attack or be taken',[k2.w*.07,k2.h*.19],B,14);
    return 'all 28 ways to build a neon stack (8 marks weighing 10), glowing orange in a block'; """]))

sp(n='03', slot=3, when=-200, who='weight 3 · Fibonacci', mode='agar', slug='fibonacci-stacks', name='How Many Stacks Weigh n: Fibonacci', check='R.checkFibonacci()', zoom=1.35,
   blurb="Each stack ends in a dot (leaving n−1) or a bar (leaving n−2), so the number of stacks weighing n is F(n+1): 1, 2, 3, 5, 8, …. Weight 3, the smallest that moves, has 3 forms; weight 11 has 144.",
   eli5="How many different armies can you build that have exactly 3 soldiers? Three dots, or a dot then a bar, or a bar then a dot: 3 ways. For 4 soldiers there are 5 ways, for 5 there are 8. Each answer is the two before it added together, because every army ends with either a dot or a bar! Those are the Fibonacci numbers, the same ones in sunflower spirals. For 11 soldiers, like your army, there are 144 different ways. The page draws a tower for each weight, tall as its count.",
   grown="ways(n) = ways(n−1) + ways(n−2), ways(0) = 1 ⇒ ways(n) = F(n+1); ways(11) = F(12) = 144. Indian prosody counted metres of short (1) and long (2) syllables this way (Pingala, c. 200 BCE; Virahanka, c. 700 CE). Allowing parts {1,3} instead gives 41 and is caught. The drawing raises 3D bars of height log ways(n) for n = 1…11 and spells out the three weight-3 forms.",
   draw=D('agar',["const F=[1,1]; for(let i=2;i<14;i++) F.push(F[i-1]+F[i-2]);",r"""
    BRD(g,cam,7,.6,'#e0b060','#f0cc80'); for(let n=1;n<=11;n++){ const x=-2.1+(n-1)*.42, h=Math.log(F[n])*.42+.05; slab(g,cam,x-.15,x+.15,.6,.9,0,h,n===11?'"""+RED+r"""':n===3?'"""+BLU+r"""':'#c98a1a',.95); mono(g,String(F[n]),cam([x-.1,.75,h+.12]),A,13); }
    ['...','.|','|.'].forEach((s,i)=>STK(g,cam,-1+i*.7,-.9,s,'"""+BLU+r"""',.15));
    txt(g,'stacks weighing n: 1, 2, 3, 5, 8, …, 144',[k2.w*.07,k2.h*.12],A,20); mono(g,'blue: the 3 forms of weight 3 · red: weight 11, F(12) = 144',[k2.w*.07,k2.h*.19],B,14);
    return 'Fibonacci towers: how many stacks weigh 1 to 11, with the three weight-3 movers built in front'; """]))

sp(n='04', slot=4, when=2026, who='weight 4 · three to move', mode='felt', slug='three-to-move', name='Three to Move: Resource, Guard, Walker', check='R.checkMove()', zoom=1.35,
   blurb="A stack moves only if it weighs at least 3: one resource, one guard and one walker. Of stacks weighing 1 to 8, 6 can move. Your weight-11 stack splits into 3 movers of 3, with a bar left behind on guard.",
   eli5="In this game nobody walks alone. To move, a group needs at least 3: one to carry the supplies (resource), one to protect (guard) and one to lead the way (walker). A single dot or a bar of 2 has to stay where it is, like a sentry. Your army of 11 can split into 3 walking groups of 3, and the last bar of 2 stays home on guard. The page shows the groups marching off each turn while the little ones stand still.",
   grown="Movable ⇔ w ≥ 3. Weight 11 = 3·3 + 2: three movers, remainder 2 (one bar) as garrison. With a 2-to-move rule the same stack would make 5 movers and is caught. Turn-based: on each turn every movable stack of the side to play may step one cell. The drawing splits an 11-stack into three marching 3-stacks and a bar that stays.",
   draw=D('felt',["",r"""
    BRD(g,cam,8,.5,'#1d6a44','#257a50'); const ph=(this.f%480)/480, step=Math.floor(ph*6);
    const M=[[-1,-1],[1,-1],[0,1]]; const P=M.map(([dx,dy])=>[dx*step*.18,dy*step*.18]); const L=[]; L.push([0,0,'|','#9aa0a8']); P.forEach(([x,y],i)=>L.push([x,y,['.|','|.','...'][i],'"""+RED+r"""']));
    L.sort((a,b)=>DEP(cam,b[0],b[1])-DEP(cam,a[0],a[1])); for(const [x,y,s,c] of L) STK(g,cam,x,y,s,c,.16);
    txt(g,'11 = 3 + 3 + 3 + 2: three movers march, a bar stays',[k2.w*.07,k2.h*.12],A,20); mono(g,'turn '+step+' · red: weight 3, one resource, one guard, one walker · grey: weight 2, cannot move',[k2.w*.07,k2.h*.19],B,14);
    return 'an army of 11 splitting into three marching groups of 3 while a bar of 2 stays on guard'; """]))

sp(n='05', slot=5, when=1612, who='weight 5 · a duel in turns', mode='felt', slug='take-a-dot-or-a-bar', name='Take a Dot or a Bar: Never Leave a Three', check='R.checkNim()', zoom=1.35,
   blurb="Each turn a player removes a dot (1) or a bar (2) from one pile; whoever takes the last wins. The losing piles are exactly the multiples of 3. A pile of 11 is a win for the player to move: take a bar, leave 9, then always answer x with 3 − x (Bachet, 1612).",
   eli5="Here's a two-player game with a pile of 11. Take turns: each turn you take away 1 (a dot) or 2 (a bar). Whoever takes the very last one wins. The secret: always leave your friend a number in the 3 times table: 9, then 6, then 3, then 0. If they take 1, you take 2; if they take 2, you take 1. So with 11, you take 2 first and you can't lose! The page plays the game turn by turn with the pile as a tower.",
   grown="Positions P(n) losing for the mover ⇔ n ≡ 0 (mod 3) for moves {1,2}; from 11 the winning move is to 9. Claude Gaspard Bachet's Problèmes plaisans (1612) has the version with moves 1–10 and target 100. Allowing a take of 3 shifts the losing piles to multiples of 4 and is caught. The drawing plays the perfect game from 11 with red as the first mover, multiples of 3 ringed.",
   draw=D('felt',["const seq=[11,9,8,6,4,3,1,0];",r"""
    BRD(g,cam,6,.55,'#1d6a44','#257a50'); const k=Math.floor((this.f%560)/70), n=seq[Math.min(k,7)], who=k%2?'blue':'red'; let s=''; let v=n; while(v>=2){ s+='|'; v-=2; } if(v) s+='.';
    STK(g,cam,0,0,s,n%3?'"""+RED+r"""':'"""+BLU+r"""',.25); for(let m=0;m<=12;m+=3){ const a=m/12*6.2832; dot(g,cam([1.5*Math.cos(a),1.5*Math.sin(a),0]),9,'"""+GOLD+r"""'); mono(g,String(m),cam([1.75*Math.cos(a),1.75*Math.sin(a),.05]),A,13); }
    txt(g,'pile '+n+(n%3?'':' · a multiple of 3: whoever must move here loses'),[k2.w*.07,k2.h*.12],A,20); mono(g,'perfect play from 11: 11 → 9 → 8 → 6 → 4 → 3 → 1 → 0 · red moves first and takes the last',[k2.w*.07,k2.h*.19],B,14);
    return 'a pile of 11 played down perfectly, one dot or bar at a time; gold rings mark the multiples of 3 you must never hand over'; """]))

sp(n='06', slot=6, when=1916, who='weight 6 · Lanchester', mode='felt', slug='square-law', name='Eight Against Six: The Square Law', check='R.checkLanchester()', zoom=1.35,
   blurb="With aimed fire each army loses units at a rate set by the other's size, so A² − B² never changes. 8 against 6, equally skilled, ends with √(64 − 36) = 5.29 survivors, not 2 (Lanchester, 1916).",
   eli5="If 8 soldiers fight 6 soldiers, you might think 2 are left at the end. But no! When every soldier aims at someone, the bigger side shoots more AND gets shot less often per soldier. So the bigger side wins with about 5 left, not 2. Being bigger counts twice. That's why in this game you never send your stacks into a fight one at a time; you join them up first. The page plays the battle in tiny turns and draws both armies shrinking.",
   grown="dA/dt = −B, dB/dt = −A ⇒ A² − B² = const; A(∞) = √(8² − 6²) = √28 = 5.29. The linear law (dA/dt = dB/dt = −kAB, area fire) conserves A − B and leaves 2; it is the planted fault. Frederick Lanchester, Aircraft in Warfare (1916). The drawing plots A(t) and B(t) as ribbons and shrinks two blocks of cubes.",
   draw=D('felt',["const TR=[]; let a=8,b=6; while(b>0.01){ TR.push([a,b]); const da=b*.004, db=a*.004; a-=da; b-=db; }",r"""
    BRD(g,cam,8,.5,'#1d6a44','#257a50'); const k=Math.min(TR.length-1,Math.floor((this.f%600)/600*TR.length*1.1)), [a,b]=TR[k];
    for(let i=0;i<Math.round(a);i++) slab(g,cam,-1.8+(i%4)*.3,-1.6+(i%4)*.3,-.6+Math.floor(i/4)*.3,-.4+Math.floor(i/4)*.3,0,.2,'"""+RED+r"""',.95);
    for(let i=0;i<Math.round(b);i++) slab(g,cam,1.0+(i%4)*.3,1.2+(i%4)*.3,-.6+Math.floor(i/4)*.3,-.4+Math.floor(i/4)*.3,0,.2,'"""+BLU+r"""',.95);
    const P=TR.slice(0,k+1).map(([x],i)=>cam([-2+i/TR.length*4,1,x*.2])), Q=TR.slice(0,k+1).map(([,y],i)=>cam([-2+i/TR.length*4,1,y*.2])); line(g,P,'"""+RED+r"""',4); line(g,Q,'"""+BLU+r"""',4);
    txt(g,'8 vs 6 → '+a.toFixed(2)+' vs '+b.toFixed(2),[k2.w*.07,k2.h*.12],A,21); mono(g,'A² − B² = 28 all the way · ends at √28 = 5.29, not 8 − 6 = 2',[k2.w*.07,k2.h*.19],B,14);
    return 'two armies of 8 (red) and 6 (blue) firing in tiny turns; ribbons trace each side shrinking until red keeps 5.29'; """]))

sp(n='07', slot=7, when=1951, who='weight 7 · three roles', mode='agar', slug='three-roles-cycle', name='Resource, Walker, Guard: A Third of Each', check='R.checkRoles()', zoom=1.35,
   blurb="Walkers raid resources, guards stop walkers, resources outbuild guards. Two commanders each answering the other's history (fictitious play, Brown 1951) settle on a third of each: the only mix that can't be exploited, and why every mover is one of each.",
   eli5="It's like rock-paper-scissors. Walkers sneak in and grab resources. Guards catch walkers. Resources build up and out-grow guards. If you always pick the same one, your enemy picks the one that beats it. So the best plan is to have the same amount of each: a third, a third, a third. Two pretend generals who keep copying the best answer to each other end up exactly there. That's why the moving group in this game is always one of each! The page spins the three roles and grows their bars.",
   grown="Payoff matrix (rows R, W, G vs columns): R·W = −1, R·G = +1, W·G = −1 cyclically; symmetric zero-sum, unique Nash equilibrium (⅓, ⅓, ⅓), value 0. Fictitious play (Brown 1951; converges for zero-sum games, Robinson 1951) over 20,000 rounds reaches 33.2/33.3/33.4%. Letting walkers also beat guards drives the mix to all-walker and is caught. The drawing turns a triangle of three role tokens with arrows and grows the frequencies.",
   draw=D('agar',["const p=R.fictitious([[0,-1,1],[1,0,-1],[-1,1,0]],3000);",r"""
    BRD(g,cam,6,.55,'#e0b060','#f0cc80'); const C=['#ffc83a','"""+RED+r"""','"""+BLU+r"""'], N=['resource','walker','guard'];
    for(let i=0;i<3;i++){ const a=t*1.2+i*2.094, x=1.2*Math.cos(a), y=1.2*Math.sin(a), j=(i+1)%3, b=t*1.2+j*2.094; STK(g,cam,x,y,'.'.repeat(1+Math.round(p[i]*6)),C[i],.2); mono(g,N[i]+' '+(p[i]*100).toFixed(1)+'%',cam([x,y,1.25]),A,13);
      line(g,[cam([x,y,.1]),cam([(x+1.2*Math.cos(b))/2*1.15,(y+1.2*Math.sin(b))/2*1.15,.1])],'#2a1a0e',3,.7); }
    txt(g,'walker > resource > guard > walker',[k2.w*.07,k2.h*.12],A,20); mono(g,'fictitious play settles on ⅓ / ⅓ / ⅓: every mover is one of each',[k2.w*.07,k2.h*.19],B,14);
    return 'three roles turning in a cycle, each tower as tall as its share after fictitious play: a third each'; """]))

sp(n='08', slot=8, when=2026, who='weight 8 · reach', mode='felt', slug='danger-diamond', name='The Danger Diamond: 25 Cells in 3 Turns', check='R.checkReach()', zoom=1.35,
   blurb="One cell a turn, no diagonals: after k turns a mover can be on any of 2k² + 2k + 1 cells, a diamond, 25 for k = 3. With diagonals it would be a 49-cell square, so a defender counts danger in diamonds.",
   eli5="A walking group moves one square per turn: forward, back, left or right, but never on a slant. So after 3 turns, where could it be? Not in a square around it, but in a diamond shape, 25 squares in all. If you're defending, that diamond is the danger zone you need to watch. The page lights up the diamond growing one turn at a time, with each square raised by how many turns it takes to reach.",
   grown="|{(x,y): |x| + |y| ≤ k}| = 2k² + 2k + 1 (L¹ ball); k = 3 → 25. With diagonal moves the L∞ ball has (2k+1)² = 49 cells, caught. The drawing raises each reachable cell to the turn it's first reached and ghosts the 49-cell square around it.",
   draw=D('felt',["",r"""
    BRD(g,cam,9,.4,'#1d6a44','#257a50'); const K=Math.floor((this.f%400)/100); const C=[]; for(let x=-3;x<=3;x++) for(let y=-3;y<=3;y++) C.push([x,y]); C.sort((a,b)=>DEP(cam,b[0]*.4,b[1]*.4)-DEP(cam,a[0]*.4,a[1]*.4));
    let n=0; for(const [x,y] of C){ const d=Math.abs(x)+Math.abs(y), X=x*.4, Y=y*.4; if(d<=K){ n++; slab(g,cam,X-.18,X+.18,Y-.18,Y+.18,0,.08+(3-d)*.12,d===0?'"""+RED+r"""':['#ffc83a','#ffa83a','#ff7a3a'][d-1]||'#ffc83a',.95); } else if(Math.max(Math.abs(x),Math.abs(y))<=K) fill(g,[cam([X-.18,Y-.18,.01]),cam([X+.18,Y-.18,.01]),cam([X+.18,Y+.18,.01]),cam([X-.18,Y+.18,.01])],'#ffffff',.15); }
    txt(g,'turn '+K+': '+n+' cells in reach (2k² + 2k + 1)',[k2.w*.07,k2.h*.12],A,20); mono(g,'diamond, not square: the pale cells would only be reachable with diagonals (49 at k = 3)',[k2.w*.07,k2.h*.19],B,14);
    return 'the diamond of cells a mover can reach in 0 to 3 turns, raised by how soon it gets there; pale cells are the square that diagonals would add'; """]))

sp(n='09', slot=9, when=1957, who='weight 9 · supply lines', mode='felt', slug='supply-percolation', name='Supply Lines: Hold 59% and You Hold It All', check='R.checkSupply()', zoom=1.3,
   blurb="A supply line is a side-to-side chain of friendly cells from your edge to the far one. On 50 × 50 boards a line gets through in 40 of 40 at 70% occupation and 0 of 40 at 50%: the switch is at 59.27% (site percolation on the square grid).",
   eli5="Your army needs a supply line: a path of your own squares, touching side to side, all the way across the board. If you hold squares scattered at random, how many do you need? With half the board, there's almost never a path. With 70%, there almost always is. In between, around 59%, it suddenly switches, like water suddenly finding a way through coffee grounds. The page fills a board little by little and lights the connected squares from the bottom edge.",
   grown="Site percolation on Z²: p_c ≈ 0.592746 (Broadbent & Hammersley 1957 named percolation). Counting diagonal neighbours lowers the threshold to ≈ 0.407, so 50% boards would almost always connect: caught (40/40 at 50%). The drawing sweeps p from 0.45 to 0.75 on a 22 × 22 board, raising cells reached from the near edge.",
   draw=D('felt',["const N=22, r=R.lcg(9), U=[...Array(N*N)].map(()=>r()); let lastp=-1, reached=null;",r"""
    const p=.45+.30*(.5-.5*Math.cos(this.f/300)); if(Math.abs(p-lastp)>.01){ lastp=p; reached=new Uint8Array(N*N); const st=[]; for(let x=0;x<N;x++) if(U[x]<p){ reached[x]=1; st.push(x); } while(st.length){ const c=st.pop(), x=c%N, y=(c/N)|0; for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){ const a=x+dx,b=y+dy; if(a<0||b<0||a>=N||b>=N) continue; const k=b*N+a; if(U[k]<p&&!reached[k]){ reached[k]=1; st.push(k); } } } }
    const sz=.2, C=[]; for(let k=0;k<N*N;k++) C.push(k); C.sort((a,b)=>DEP(cam,(b%N-N/2)*sz,((b/N|0)-N/2)*sz)-DEP(cam,(a%N-N/2)*sz,((a/N|0)-N/2)*sz)); let top=false;
    for(const k of C){ const x=(k%N-N/2)*sz, y=((k/N|0)-N/2)*sz; if(U[k]<p){ const on=reached[k]; if(on&&(k/N|0)===N-1) top=true; slab(g,cam,x,x+sz*.9,y,y+sz*.9,0,on?.22:.06,on?'#ffc83a':'#5aa07a',.95); } }
    txt(g,'held: '+(p*100).toFixed(0)+'% · '+(top?'supply line through':'no line through'),[k2.w*.07,k2.h*.12],A,21); mono(g,'gold: cells joined to the near edge side by side · switch at 59.27%',[k2.w*.07,k2.h*.19],B,14);
    return 'a board filling between 45% and 75%; gold cells are joined to the near edge, and past about 59% they reach all the way across'; """], pitch='.65'))

sp(n='10', slot=10, when=1970, who='weight 10 · the glider (neon)', mode='agar', slug='glider-walks', name='The Glider: A Walker Made of the Rule', check='R.checkGlider()', zoom=1.35,
   blurb="In Conway's Life (1970) a cell is born with exactly 3 neighbours and survives with 2 or 3. The five-cell glider is the same shape one cell down and one across after 4 turns: a walker made of nothing but the rule.",
   eli5="Imagine a board where the squares themselves are alive. An empty square with exactly 3 living neighbours comes alive; a living one with 2 or 3 neighbours stays alive; any other dies of loneliness or crowding. Out of these simple rules, a little shape of 5 squares, the glider, walks across the board all by itself, one step every 4 turns! Nobody tells it to move. This is the weight-10 page, neon's number. The page runs a fleet of gliders on a 3D board.",
   grown="B3/S23 (Conway; published by Gardner, Scientific American, Oct 1970). The glider has period 4 and displacement (1,1): speed c/4. Removing survival on 3 (B3/S2) kills it in 4 generations; caught. The drawing runs five gliders on a 24 × 24 torus with cubes risen by age.",
   draw=D('agar',["const N=24; let L=new Set(); for(const [ox,oy] of [[2,2],[10,4],[4,12],[15,15],[18,6]]) for(const [x,y] of [[1,0],[2,1],[0,2],[1,2],[2,2]]) L.add(((ox+x)%N)+','+((oy+y)%N));",r"""
    if(this.f%14===0){ const nb=new Map(); for(const k of L){ const [x,y]=k.split(',').map(Number); for(let dx=-1;dx<=1;dx++) for(let dy=-1;dy<=1;dy++) if(dx||dy){ const q=((x+dx+N)%N)+','+((y+dy+N)%N); nb.set(q,(nb.get(q)||0)+1); } } const o=new Set(); for(const [k,c] of nb) if(L.has(k)?(c===2||c===3):c===3) o.add(k); L=o; }
    BRD(g,cam,12,.38,'#e0b060','#f0cc80'); const sz=.19, C=[...L].map(k=>k.split(',').map(Number)); C.sort((a,b)=>DEP(cam,(b[0]-N/2)*sz,(b[1]-N/2)*sz)-DEP(cam,(a[0]-N/2)*sz,(a[1]-N/2)*sz));
    for(const [x,y] of C){ const X=(x-N/2)*sz, Y=(y-N/2)*sz; slab(g,cam,X,X+sz*.9,Y,Y+sz*.9,0,.18,'"""+NE+r"""',.95); }
    txt(g,'B3/S23 · '+L.size+' live cells · five gliders',[k2.w*.07,k2.h*.12],A,20); mono(g,'born on 3, survive on 2 or 3 · each glider: same shape, one cell over, every 4 turns',[k2.w*.07,k2.h*.19],B,14);
    return 'five gliders walking diagonally across a 3D Life board, each made of nothing but the birth and survival rule'; """]))

sp(n='11', slot=11, when=1971, who='weight 11 · your army', mode='agar', slug='immigration-two-armies', name='Two Armies on One Life Board', check='R.checkImmigration()', zoom=1.3,
   blurb="Each newborn takes the colour of most of its three parents (the Immigration variant). From a random 30 × 30 start, red left and blue right, after 60 turns the live cells are exactly the plain-Life cells (179, 74 red): colour never changes who lives, only whose they are.",
   eli5="Now put two armies on the living board: red on the left, blue on the right. The rules are the same, but when a new square is born it joins whichever colour most of its 3 parents were. Here's the surprise: the colours never change which squares live or die. You could paint everything grey and get exactly the same pattern! Colour only decides who owns each square. This is the weight-11 page, the same as your army. The page runs the two-colour war live.",
   grown="Two-colour Life with majority inheritance; births and deaths depend only on neighbour counts, so the support equals plain Life for all time. After 60 generations from a 35% random 30 × 30 soup: 179 cells in both, 74 red. Letting births require 3 parents of one colour breaks this (74 vs 179) and is caught. The drawing runs the board live, red and blue cubes.",
   draw=D('agar',["const N=30, r=R.lcg(11); let A0=new Map(); for(let x=0;x<N;x++) for(let y=0;y<N;y++) if(r()<.35) A0.set(x+','+y,x<15?0:1); let gen=0; const A00=new Map(A0);",r"""
    if(this.f%12===0){ A0=R.immig(A0,true); gen++; if(gen>240||A0.size<10){ A0=new Map(A00); gen=0; } }
    BRD(g,cam,10,.48,'#e0b060','#f0cc80'); const sz=.16, C=[...A0].map(([k,c])=>[...k.split(',').map(Number),c]); C.sort((a,b)=>DEP(cam,(b[0]-N/2)*sz,(b[1]-N/2)*sz)-DEP(cam,(a[0]-N/2)*sz,(a[1]-N/2)*sz)); let red=0;
    for(const [x,y,c] of C){ if(!c) red++; const X=(x-N/2)*sz, Y=(y-N/2)*sz; slab(g,cam,X,X+sz*.9,Y,Y+sz*.9,0,.14,c?'"""+BLU+r"""':'"""+RED+r"""',.95); }
    txt(g,'turn '+gen+' · red '+red+' · blue '+(A0.size-red),[k2.w*.07,k2.h*.12],A,20); mono(g,'same cells as plain Life, always: colour decides who owns, never who lives',[k2.w*.07,k2.h*.19],B,14);
    return 'red and blue armies on one Life board; newborns take their parents\' majority colour'; """]))

sp(n='12', slot=12, when=2026, who='weight 12 · conservation', mode='felt', slug='split-and-merge', name='Split and Merge: No Unit Made or Lost', check='R.checkConserve()', zoom=1.35,
   blurb="Every split peels a mover of 3 off a stack, every merge adds two stacks together, so moving never makes or loses units: 5,000 random splits and merges keep the army at exactly 102 units. Only resources (+1 each) and battle change the total.",
   eli5="Your stacks can split apart into groups of 3 or join together into one big stack. But just moving them around can't make new soldiers or lose any, like pouring water between cups: the water stays the same. The page shuffles 20 stacks through 5,000 splits and joins and the total is still exactly 102. Only finding resources or fighting changes it. You can watch the towers split and merge while the counter stays still.",
   grown="Invariant: Σ w is unchanged by split (w → (w − 3) + 3) and merge (a + b). 20 stacks of weight 3–8, 5,000 random operations: total 102 throughout. A merge that loses one unit drops it to 5 and is caught. The drawing animates towers splitting and merging with the total on top.",
   draw=D('felt',["const r=R.lcg(12); let St=[...Array(12)].map(()=>3+Math.floor(r()*6)); const T0=St.reduce((a,b)=>a+b);",r"""
    if(this.f%40===0){ if(r()<.5&&St.length>4){ const a=St.splice(Math.floor(r()*St.length),1)[0], j=Math.floor(r()*St.length); St[j]+=a; } else { const j=Math.floor(r()*St.length); if(St[j]>=6){ St.push(3); St[j]-=3; } } }
    BRD(g,cam,8,.55,'#1d6a44','#257a50'); const C=St.map((w,i)=>[((i%5)-2)*.75,(Math.floor(i/5)-1)*.75,w]); C.sort((a,b)=>DEP(cam,b[0],b[1])-DEP(cam,a[0],a[1]));
    for(const [x,y,w] of C){ let s=''; let v=w; while(v>=2){ s+='|'; v-=2; } if(v) s+='.'; const z=STK(g,cam,x,y,s,w>=3?'"""+RED+r"""':'#9aa0a8',.16); mono(g,String(w),cam([x,y,z+.12]),A,13); }
    txt(g,'total '+St.reduce((a,b)=>a+b)+' units in '+St.length+' stacks (started '+T0+')',[k2.w*.07,k2.h*.12],A,20); mono(g,'splits take 3 off, merges add: moving never makes or loses a unit',[k2.w*.07,k2.h*.19],B,14);
    return 'stacks splitting off movers of 3 and merging together while the army total never changes'; """]))

sp(n='13', slot=13, when=1905, who='weight 13 · the blind walker', mode='agar', slug='blind-walker', name='The Blind Walker: √n Cells in n Turns', check='R.checkWander()', zoom=1.35,
   blurb="A walker that picks a random direction each turn ends, on average, a squared distance n from home after n turns (98.9 over 4,000 walkers of 100 turns): only √100 = 10 cells. Crossing a 40-cell board blind takes about 1,600 turns; sensing takes 40.",
   eli5="Imagine a walker with a blindfold who takes one step each turn in a random direction. After 100 turns, how far has it got? Not 100 squares: only about 10, because it keeps wandering back and forth. To get 40 squares away blind, it needs about 1,600 turns! A walker that can see where to go gets there in 40. That's why seeing (sensing) wins wars on page 14. The page lets 60 blind walkers wander from the middle with a ring showing the √n distance.",
   grown="Simple random walk on Z²: E|X_n|² = n; measured 98.9 at n = 100 over 4,000 walks (Pearson's 1905 'problem of the random walk'). A 10% drift east inflates it to 491 and is caught. The drawing walks 60 walkers from the centre with their trails and a ring of radius √n.",
   draw=D('agar',["const r=R.lcg(13); let W=[...Array(60)].map(()=>({x:0,y:0,tr:[[0,0]]})), n=0;",r"""
    if(this.f%3===0){ n++; for(const w of W){ const u=r(); if(u<.25) w.x++; else if(u<.5) w.x--; else if(u<.75) w.y++; else w.y--; w.tr.push([w.x,w.y]); } if(n>400){ W.forEach(w=>{w.x=0;w.y=0;w.tr=[[0,0]];}); n=0; } }
    BRD(g,cam,8,.55,'#e0b060','#f0cc80'); const sc=.075, ring=[]; for(let a=0;a<=6.3;a+=.1) ring.push(cam([Math.sqrt(n)*sc*Math.cos(a),Math.sqrt(n)*sc*Math.sin(a),.02])); line(g,ring,'"""+BLU+r"""',4);
    for(const w of W){ line(g,w.tr.slice(-60).map(([x,y])=>cam([x*sc,y*sc,.03])),'rgba(181,50,26,.35)',1.5); STK(g,cam,w.x*sc,w.y*sc,'.','"""+RED+r"""',.05); }
    txt(g,'turn '+n+' · blind walkers average √'+n+' = '+Math.sqrt(n).toFixed(1)+' cells',[k2.w*.07,k2.h*.12],A,20); mono(g,'blue ring: radius √n · to cross 40 cells blind: ~1,600 turns; sensing: 40',[k2.w*.07,k2.h*.19],B,14);
    return 'sixty blind walkers wandering from the centre with fading trails; the blue ring grows only as the square root of the turns'; """]))

sp(n='14', slot=None, when=None, who='all thirteen', mode='felt', slug='cellular-war', name='Cellular Warfare: Sensing Beats Wandering, and the Ledger', check='R.checkAll(U)', zoom=1.35,
   blurb="Two armies of six stacks on an 18 × 18 board with 70 resources, 300 turns, every stack under the 3-to-move rule: the army that senses beats the army that wanders in 40 of 40 games; wanderer against wanderer (control) the first side wins 23 of 40. Then a blind colony, and the ledger.",
   eli5="Now the real war! Red and blue each get six stacks. Every turn, any stack with at least 3 (resource, guard, walker) can step one square. Gold squares are resources: step on one and you get +1. When two enemy stacks meet, the bigger one wins but loses as many soldiers as the smaller one had. Red can SEE: it heads for resources and for smaller enemies, and steps away from bigger ones. Blue wanders blindfolded. Red wins all 40 games! When both sides wander, it's about a coin toss. Then, like always, the page re-checks every page this world has ever built.",
   grown="Rules: 18 × 18 board, 70 resource cells, 6 stacks each of weight 3–5, alternate turns (turn-based), stacks of weight ≥ 3 move one cell (no diagonals); resource +1; own stacks merge; enemy contact: larger survives with w_a − w_b, equal both die; 300 turns; winner by total weight. Sensing policy: nearest resource or strictly smaller enemy (Manhattan), sidestep a larger enemy. Sensing vs wandering: 40/40 over seeds 100–139; wandering vs wandering (control): 23/40 for the first side. With sensing off the result falls to 23/40 and is caught as blind. Then the thirteen checks, a blind colony rejected, and the cumulative ledger below. The drawing plays a game live in 3D.",
   draw=D('felt',["let Wg=null, seed=100; const res=R.lastAll||R.CHECKS.map(()=>({ok:true}));",r"""
    if(!Wg||Wg.turn>300){ Wg=R.war(seed++,true,false,true); } if(this.f%5===0) Wg.step();
    const N=Wg.N, sz=.24; BRD(g,cam,N,sz,'#1d6a44','#257a50'); for(let k=0;k<N*N;k++) if(Wg.res[k]){ const X=(k%N-N/2)*sz, Y=((k/N|0)-N/2)*sz; slab(g,cam,X+.05,X+sz-.05,Y+.05,Y+sz-.05,0,.05,'"""+GOLD+r"""',.95); }
    const C=Wg.st.slice(); C.sort((a,b)=>DEP(cam,(b.x-N/2)*sz,(b.y-N/2)*sz)-DEP(cam,(a.x-N/2)*sz,(a.y-N/2)*sz));
    for(const u of C){ const X=(u.x-N/2+.5)*sz, Y=(u.y-N/2+.5)*sz; slab(g,cam,X-.09,X+.09,Y-.09,Y+.09,0,.06*u.v,u.s?'"""+BLU+r"""':'"""+RED+r"""',.95); mono(g,String(u.v),cam([X,Y,.06*u.v+.1]),A,12); }
    txt(g,'turn '+Wg.turn+' · red senses '+Wg.total(0)+' · blue wanders '+Wg.total(1),[k2.w*.07,k2.h*.12],A,20); mono(g,'gold: resources +1 · towers: stack weight · 3 to move · over 40 games sensing wins 40',[k2.w*.07,k2.h*.19],B,14);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'"""+GOLD+r"""':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return 'a live game: red stacks that sense against blue stacks that wander, towers as tall as their weight, gold resources · gold tiles: the thirteen pages, re-proved · the ledger of every batch is below'; """], pitch='.7'))

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
ART = ART.replace("const P={glow:","const P={agar:['#ffe39a','#c98a1a','#3a1a00'],felt:['#2f9a5a','#0c4a30','#06281a'],glow:")
ART = ART.replace("||kind==='glow'||kind==='crystal'){","||kind==='glow'||kind==='crystal'||kind==='agar'||kind==='felt'){")
assert "agar:['#ffe39a'" in ART and "kind==='felt'" in ART

def slot_svg(slot, when, who):
    W=620; H=96; x0=40; x1=W-40; xs=lambda w: x0+(w-.5)/13*(x1-x0); F=[1,1]
    for i in range(14): F.append(F[-1]+F[-2])
    import math
    s=['<svg class="nest" viewBox="0 0 %d %d" role="img" aria-label="%s">'%(W,H,('stack weights 1 to 13, bars as tall as the number of stacks of that weight' if slot is None else who))]
    s.append('<rect x="%d" y="58" width="%d" height="6" fill="#0c4a30"/>'%(x0-6,x1-x0+12))
    for w in SLOTS:
        x=xs(w); h=6+math.log(F[w])*5.2; on=(slot is None) or (w==slot)
        s.append('<rect x="%.1f" y="%.1f" width="14" height="%.1f" fill="%s"/>'%(x-7,58-h,h,'#e8402a' if on else ('#ff5a2a' if w==10 else '#c98a1a')))
        s.append('<text x="%.1f" y="76" font-size="9" font-family="Courier New,monospace" text-anchor="middle" fill="#3a1a00">%s</text>'%(x,FORM[w]))
    if slot is not None:
        s.append('<text x="%d" y="92" font-size="13" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#0c4a30">%s · weight %d = %s</text>'%(W//2,who,slot,FORM[slot]))
    else: s.append('<text x="%d" y="92" font-size="13" font-family="Georgia,serif" font-weight="700" text-anchor="middle" fill="#0c4a30">weights 1 → 13 · bar height = how many stacks weigh that much (Fibonacci) · orange: neon, 10</text>'%(W//2))
    s.append('</svg>'); return ''.join(s)
