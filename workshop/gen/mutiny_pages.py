exec(open('/home/claude/mayhem/half8_pages.py',encoding='utf-8').read())
INK = INK.replace("wood:['#7a4a22','#c89a62']};","wood:['#7a4a22','#c89a62'],crt:['#0b3a33','#1f6b5a'],beige:['#b3a582','#efe5c8']};")
INK = INK.replace("} else if(mode==='wood'){", "} else if(mode==='crt'){ g.globalAlpha=.16; g.fillStyle='#000'; for(let y=0;y<k2.h;y+=3) g.fillRect(0,y,k2.w,1); g.globalAlpha=.25; const vg=g.createRadialGradient(k2.w/2,k2.h/2,k2.w*.3,k2.w/2,k2.h/2,k2.w*.75); vg.addColorStop(0,'rgba(0,0,0,0)'); vg.addColorStop(1,'rgba(0,20,10,.9)'); g.fillStyle=vg; g.fillRect(0,0,k2.w,k2.h); } else if(mode==='beige'){ g.globalAlpha=.22; g.fillStyle='#5a4a2a'; for(let i=0;i<9;i++) g.fillRect(k2.w-130,k2.h*.2+i*14,90,5); g.globalAlpha=.08; for(let i=0;i<400;i++) g.fillRect((i*97)%k2.w,(i*53)%k2.h,2,2); } else if(mode==='wood'){")
PH='#8dffb8'; AM='#ffb347'
S = []
SLOTS = [1977,1981,1981.5,1982,1983,1984,1984.5,1985,1986,1987,1988,1989,1994]

sp(n='01', slot=1977, when=1977, who='Motorola 6800', mode='crt', slug='halt-and-catch-fire-opcode', name='Halt and Catch Fire: The Opcode', check='R.checkHCF()', zoom=1.35,
   blurb="1977 · the undocumented Motorola 6800 instruction nicknamed HCF: the chip stops running code and its address counter just counts, putting all 65,536 addresses on the bus in turn, one per clock: at 1 MHz the whole memory map is swept every 65.5 ms.",
   eli5="A computer chip has a counter that points at the next instruction to run, like a finger moving down a recipe. Engineers found a secret, undocumented instruction on one old chip that made the finger stop reading and just slide down the page forever, touching every line, over and over. People joked it would make the chip 'catch fire'! It didn't really, but you could watch the finger zooming along on a special screen called an oscilloscope. The page counts every address the finger touches before it starts again: 65,536 of them.",
   grown="HCF ('Halt and Catch Fire'): on the Motorola 6800 certain undocumented opcodes (0x9D, 0xDD) put the processor into a mode where it continuously reads successive memory locations, incrementing the address bus without executing; it was described in BYTE in 1977 and used for testing address lines. With a 16-bit address bus the counter visits 65,536 distinct addresses before repeating; at 1 MHz (one read per cycle) a full sweep takes 65.5 ms, and the address lines toggle as a binary counter (A0 fastest, A15 slowest). An 8-bit counter would wrap after 256 and is caught. The drawing shows the 16 address lines as stacked square waves in 3D. The name later titled a TV drama about the PC industry; this page is about the opcode.",
   draw=r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD('crt')+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.15,.35,10,__Z__), ph=this.f*2;
    for(let b=0;b<16;b++){ const P=[]; const per=2**(b+1); for(let x=0;x<=160;x++){ const a=Math.floor(x+ph); const v=Math.floor(a/(2**b))%2; P.push(cam([-2.4+x*.03,b*.18-1.3,v*.12])); } line(g,P,b<8?'"""+PH+r"""':'"""+AM+r"""',1.8,.95); mono(g,'A'+b,cam([-2.65,b*.18-1.3,0]),'"""+PH+r"""',11); }
    txt(g,'address bus, all 16 lines: a counter running wild',[k2.w*.07,k2.h*.12],'"""+PH+r"""',19); mono(g,'65,536 addresses · one per clock · 65.5 ms a sweep at 1 MHz',[k2.w*.07,k2.h*.19],'"""+AM+r"""',15);
    return 'the 16 address lines as square waves: A0 flips every clock, A15 once a sweep; together they count through every address'; };""")

sp(n='02', slot=1981, when=1981, who='Intel 8088', mode='beige', slug='segment-offset-addressing', name='Segment:Offset — One Byte, 4,096 Names', check='R.checkSegments()', zoom=1.35,
   blurb="1981 · the Intel 8088 in the IBM PC builds a 20-bit address as segment × 16 + offset from two 16-bit registers, reaching 1 MB. Segments overlap every 16 bytes, so 4,096 different pairs name the same byte; FFFF:FFFF points past the 1 MB edge and wraps.",
   eli5="Imagine a street where every house has two numbers: a block number and a house number inside the block. But the blocks overlap: each new block starts just 16 houses after the last one. So the same house can be called 'block 1, house 50' or 'block 2, house 34' and lots of other ways too. The chip in the first IBM PC worked exactly like that, to reach a million memory slots with numbers that only went up to 65,535. The page counts how many different names one single memory slot has: 4,096!",
   grown="The 8086/8088 real-mode address is (segment << 4) + offset, 20 bits (1 MiB). For physical 0x12345 the segment can be any value with 0 ≤ 0x12345 − 16·seg ≤ 0xFFFF, which is 4,096 values (seg 0x0235–0x1234), so 4,096 segment:offset pairs alias it. FFFF:FFFF = 0x10FFEF, 65,520 bytes above 1 MiB; the 8088 has 20 address lines and wraps to low memory (the A20 line later on the 286). Shifting by 8 instead of 4 gives 256 aliases and is caught. The drawing stacks overlapping segments as bars and lights the column they share.",
   draw=r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD('beige')+r""" const cam=Vz(k2,-.5+Math.sin(t*.3)*.2,.45,10,__Z__), K=40, hit=1.2;
    for(let i=0;i<K;i++){ const x0=-2.4+i*.06, z=i*.04-.9; slab(g,cam,x0,x0+1.6,-.05,.05,z,z+.03,i%2?LA:TQ,.75); }
    slab(g,cam,hit-.01,hit+.01,-.15,.15,-.95,.75,RD,.9); const k=Math.floor(this.f/8)%K; slab(g,cam,-2.4+k*.06,-2.4+k*.06+1.6,-.06,.06,k*.04-.9,k*.04-.87,GO,.95);
    txt(g,'segment × 16 + offset: the overlapping blocks',[k2.w*.07,k2.h*.12],BK,19); mono(g,'0x12345 has 4,096 names · FFFF:FFFF = 0x10FFEF wraps',[k2.w*.07,k2.h*.19],RD,15);
    return 'each bar is a 64 KB segment starting 16 bytes after the last; the red post is one byte, reached by every segment that crosses it'; };""")

sp(n='03', slot=1981.5, when=1981, who='IBM CGA', mode='crt', slug='cga-sixteen-kilobytes', name='CGA: Four Colours in 16 KB', check='R.checkCGA()', zoom=1.35,
   blurb="1981 · the IBM Color Graphics Adapter had 16 KB of video memory: 320×200 at 2 bits a pixel (4 colours) needs 16,000 bytes and 640×200 at 1 bit 16,000, just under 16,384. A third bit would need 24,000 bytes, which is why the low-resolution mode stopped at four colours.",
   eli5="Every dot on an old computer screen needed a little bit of memory to remember its colour. The first IBM colour card only had 16,384 memory boxes. With 4 colours, each dot needs 2 tiny switches, so 64,000 dots need 16,000 boxes. That just fits! With 8 colours, each dot would need 3 switches, and that's 24,000 boxes, way too many. So the pictures had only four colours. The page does the sums.",
   grown="IBM CGA (1981): 16 KiB video RAM. Modes: 320×200, 2 bpp, 4 colours (64,000 pixels × 2 bits = 16,000 bytes); 640×200, 1 bpp (16,000 bytes); text modes 40/80 columns. Both graphics modes fit in 16,384 bytes with 384 to spare (the memory is interleaved by scan line in two 8 KB banks). 3 bpp at 320×200 needs 24,000 bytes and is caught. The drawing tilts a 4-colour pixel field on the screen and fills the memory gauge.",
   draw=r"""let t=0; const CG=['#000000','#55ffff','#ff55ff','#ffffff'];
  return k2=>{ t+=.004; this.f++; """+HEAD('crt')+r""" const cam=Vz(k2,-.3+Math.sin(t*.25)*.2,.55,10,__Z__), W=40, H=25, fillN=Math.min(W*H,Math.floor(this.f*3)%(W*H+200));
    for(let j=0;j<H;j++) for(let i=0;i<W;i++){ const k=j*W+i; if(k>fillN) continue; const c=((i*7+j*3+((i*j)>>3))%4); const x=-2+i*.1, y=-1.25+j*.1; fill(g,[cam([x,y,0]),cam([x+.1,y,0]),cam([x+.1,y+.1,0]),cam([x,y+.1,0])],CG[c],.9); }
    const used=Math.min(16000,fillN*16); slab(g,cam,2.3,2.5,-1.2,-1.0,0,1.6,'#0d2a24',.6); slab(g,cam,2.3,2.5,-1.2,-1.0,0,1.6*used/16384,'"""+PH+r"""',.95);
    txt(g,'320 × 200 × 2 bits = 16,000 bytes of 16,384',[k2.w*.07,k2.h*.12],'"""+PH+r"""',19); mono(g,'a third bit would need 24,000 · so: four colours',[k2.w*.07,k2.h*.19],'"""+AM+r"""',15);
    return 'pixels in the four-colour palette filling the screen, and the 16 KB video memory filling beside it'; };""")

sp(n='04', slot=1982, when=1982, who='the clean-room BIOS', mode='beige', slug='clean-room-bios-checksum', name='The Clean-Room BIOS: Bytes That Sum to Zero', check='R.checkBIOS()', zoom=1.35,
   blurb="1982 · a compatible PC must honour the expansion-ROM rule: 55 AA, a length in 512-byte blocks, and all bytes summing to 0 mod 256. Clone makers had to meet such rules by writing their own code from specifications (clean room), never copying IBM's. One flipped bit and the machine refuses the ROM.",
   eli5="When the first computer copies were made in the early 1980s, the copiers weren't allowed to copy the original company's secret startup program. So they used a 'clean room': one team wrote down only what the program must do, and a different team, who had never seen the original, wrote new code to do it. Part of the rules is a checksum: when you add up every number stored in the memory chip, the total must end up as zero (counting round like a clock with 256 hours). If even one tiny bit is wrong, the total isn't zero and the computer knows! The page checks a chip and then breaks one bit.",
   grown="Option/expansion ROM header: bytes 0x55 0xAA, a length byte in 512-byte units, then code; the BIOS POST sums all bytes mod 256 and accepts the ROM only if the sum is 0 (the image includes a checksum byte to make it so). The page builds an 8 KB image with that header and checksum, verifies sum ≡ 0, then flips one bit and shows the sum becomes nonzero. Early-1980s PC clone makers produced compatible BIOS firmware by clean-room design (specification writers separated from implementers) to avoid copyright infringement. An off-by-one checksum byte is caught. The drawing turns a ROM chip and runs the byte sum round a 256-step dial.",
   draw=r"""let t=0; const B=R.rom(8192,7);
  return k2=>{ t+=.004; this.f++; """+HEAD('beige')+r""" const cam=Vz(k2,Math.sin(t*.3)*.5+.3,.5,10,__Z__), k=Math.min(8192,Math.floor(this.f*24)%8400); let s=0; for(let i=0;i<k;i++) s+=B[i];
    slab(g,cam,-1.4,1.4,-.5,.5,0,.22,'#2a2620',.95); for(let i=0;i<14;i++) for(const sd of [-1,1]) slab(g,cam,-1.3+i*.2,-1.22+i*.2,sd*.5,sd*.62,-.12,.08,'#c8c0b0',.95); mono(g,'55 AA · 8 KB',cam([-.6,0,.24]),'#e8e2d0',14);
    const r=.9, a=(s%256)/256*6.2832; const P=[]; for(let u=0;u<=6.3;u+=.1) P.push(cam([1.9+r*Math.cos(u),0,.9+r*Math.sin(u)])); line(g,P,BK,2); line(g,[cam([1.9,0,.9]),cam([1.9+r*Math.sin(a),0,.9+r*Math.cos(a)])],RD,4);
    txt(g,'running sum mod 256: '+(s%256)+(k>=8192?'  → 0, accepted':''),[k2.w*.07,k2.h*.12],BK,19); mono(g,'byte '+k+' of 8,192 · one flipped bit and the sum is not 0',[k2.w*.07,k2.h*.19],RD,15);
    return 'a ROM chip and its byte sum going round a 256-step dial; the last byte brings it home to 0'; };""")

sp(n='05', slot=1983, when=1983, who='the spreadsheet', mode='crt', slug='spreadsheet-recalculation-order', name='The Spreadsheet: Recalculate in the Right Order', check='R.checkSpreadsheet()', zoom=1.4,
   blurb="1983 · electronic spreadsheets (VisiCalc 1979, Lotus 1-2-3 1983) recalculate each cell after the cells it reads. In dependency order A1 = 14, B1 = 17, C1 = 238; one naive pass in row order gets A1, B1 and C1 wrong; a sheet where two cells need each other is caught as circular.",
   eli5="A spreadsheet is a grid of boxes where some boxes hold numbers and some hold little sums like 'this box is that box times two'. When a number changes, the computer has to redo the sums, but in the right order: you can't work out a box before the boxes it depends on! The page sets up five boxes, works them out in the right order, and shows that doing them simply top to bottom gives wrong answers. And if two boxes each need the other one first, it spots the trap.",
   grown="Spreadsheet recalculation is a topological sort of the cell dependency graph: evaluate each cell after its precedents. Sheet: A1 = B2*2, A2 = 3, B1 = A1+A2, B2 = A2+4, C1 = B1*A1 → A2 3, B2 7, A1 14, B1 17, C1 238. A single pass in sorted key order (A1 first) reads B2 as empty and yields A1 = 0, B1 = 3, C1 = 0 (caught). A two-cell cycle (A1 = B1+1, B1 = A1+1) is detected as a circular reference. VisiCalc (1979) recalculated row- or column-wise in repeated passes; later products used dependency ordering. The drawing lifts the cells in evaluation order with arrows for dependencies.",
   draw=r"""let t=0; const POS={A1:[0,0],A2:[0,1],B1:[1,0],B2:[1,1],C1:[2,0]}, ORDER=['A2','B2','A1','B1','C1'], VAL=R.evalSheet(R.SHEET,false);
  return k2=>{ t+=.004; this.f++; """+HEAD('crt')+r""" const cam=Vz(k2,-.4+Math.sin(t*.3)*.2,.6,10,__Z__), k=Math.floor(this.f/45)%7;
    const at=c=>{ const [x,y]=POS[c]; return [-1.4+x*1.4,-.6+y*1.2]; };
    for(let x=0;x<4;x++) for(let y=0;y<3;y++) fill(g,[cam([-2.1+x*1.4,-1.2+y*1.2,0]),cam([-.7+x*1.4,-1.2+y*1.2,0]),cam([-.7+x*1.4,y*1.2,0]),cam([-2.1+x*1.4,y*1.2,0])],'#0d2a24',.6,'"""+PH+r"""');
    for(const c in R.SHEET){ const [x,y]=at(c); const i=ORDER.indexOf(c), on=i<k, h=on?.25+VAL[c]/238*1.2:.05; slab(g,cam,x-.5,x+.5,y-.4,y+.4,0,h,on?'"""+PH+r"""':'#1f4a40',.85); mono(g,c+(on?'='+VAL[c]:''),cam([x-.35,y,h+.05]),on?'#eafff2':'"""+PH+r"""',13);
      for(const d of (R.SHEET[c].match(/[A-Z]\d/g)||[])){ const [a,b]=at(d); line(g,[cam([a,b,.3]),cam([x,y,.3])],'"""+AM+r"""',1.5,.7); } }
    txt(g,'evaluate each cell after the cells it reads',[k2.w*.07,k2.h*.12],'"""+PH+r"""',19); mono(g,'A2 → B2 → A1 → B1 → C1 = 238 · a naive pass gets 0',[k2.w*.07,k2.h*.19],'"""+AM+r"""',15);
    return 'the cells rise in dependency order with their values; amber arrows show which cells each one reads'; };""")

sp(n='06', slot=1984, when=1984, who='LZW', mode='beige', slug='lzw-growing-dictionary', name='LZW: A Dictionary That Builds Itself', check='R.checkLZW()', zoom=1.35,
   blurb="1984 · Welch's LZW (Unix compress, GIF): the dictionary grows with every new string, and the decoder rebuilds the same dictionary from the codes alone. A 635-character modem banner becomes 191 twelve-bit codes, 45% of the raw size, and decodes back exactly.",
   eli5="Imagine you and a friend are sending each other long messages, and you agree: every time a new chunk of letters appears, you both give it a number. The next time that chunk comes up, you just send the number instead of all the letters! The clever part is that your friend can build exactly the same list of numbers just by reading what you send, so you never have to share the list. That's how old computers squeezed files to send them over slow phone lines. The page squeezes a message and unsqueezes it perfectly.",
   grown="LZW (Lempel–Ziv–Welch, Welch 1984): start with 256 single-byte codes; read the longest prefix w in the dictionary, emit its code, add w+next char as a new code. The decoder mirrors this, handling the special case where a code refers to the entry being created (w + w[0]). On a 635-character repetitive banner: 191 codes; at 12 bits per code that is 2,292 bits vs 5,080 raw (45%); decoding reproduces the input exactly. A decoder that files new entries one slot off fails to round-trip and is caught. Used in Unix compress (1985) and GIF (1987). The drawing stacks the dictionary as a growing tower as the text streams in.",
   draw=r"""let t=0; const C=R.lzw(R.TEXT);
  return k2=>{ t+=.004; this.f++; """+HEAD('beige')+r""" const cam=Vz(k2,-.4+Math.sin(t*.3)*.25,.45,10,__Z__), k=Math.min(C.length,Math.floor(this.f/3)%(C.length+40));
    for(let i=0;i<k;i++){ const c=C[i], ring=Math.floor(i/48), a=(i%48)/48*6.2832, r=1.4-ring*.18; const x=r*Math.cos(a), y=r*Math.sin(a), z=ring*.32-1; slab(g,cam,x-.05,x+.05,y-.05,y+.05,z,z+(c<256?.08:.08+(c-256)/600),c<256?'#9a8a6a':TQ,.9); }
    txt(g,'codes: '+k+' · new dictionary words: '+Math.max(0,k-1),[k2.w*.07,k2.h*.12],BK,19); mono(g,'635 characters → 191 codes · 45% · decodes exactly',[k2.w*.07,k2.h*.19],RD,15);
    return 'each output code as a post, spiralling upward; grey posts are single letters, teal ones are learned chunks, taller the later they were learned'; };""")

sp(n='07', slot=1984.5, when=1984, who='XMODEM-CRC', mode='crt', slug='xmodem-crc-bursts', name='XMODEM-CRC: Catching Every Short Burst', check='R.checkCRC()', zoom=1.35,
   blurb="1984 · XMODEM-CRC sends each 128-byte block with a 16-bit CRC instead of an 8-bit sum. On 20,000 random blocks hit by a burst of 1–16 flipped bits, the CRC caught every one, as the algebra guarantees; the old checksum let 42 through.",
   eli5="When computers sent files over noisy phone lines, crackles could flip some of the 1s and 0s. So each chunk of the file came with a little 'fingerprint' number, and the receiver checked it. The old fingerprint was just adding all the numbers up, and sometimes two mistakes cancelled out and nobody noticed! The newer fingerprint, called a CRC, uses clever division maths and catches every short burst of crackle. The page crackles 20,000 chunks and counts what each fingerprint catches.",
   grown="CRC-16-CCITT (polynomial 0x1021, x¹⁶+x¹²+x⁵+1), as in XMODEM-CRC (1984), detects all burst errors of length ≤ 16 bits (a burst's error polynomial x^i·B(x) with deg B < 16 is never divisible by a degree-16 generator with nonzero constant term). Test: 20,000 random 128-byte blocks, each hit by a burst of length 1–16 (end bits flipped, interior random): CRC misses 0; the 8-bit modular sum misses 42 (bursts across two bytes whose changes cancel mod 256). Running the plain sum in place of the CRC is caught. The drawing runs blocks past with bursts in red and two counters.",
   draw=r"""let t=0; let missC=0, missS=0, n=0; const r=R.lcg(5);
  return k2=>{ t+=.004; this.f++; """+HEAD('crt')+r""" const cam=Vz(k2,-.35+Math.sin(t*.3)*.15,.4,10,__Z__);
    if(this.f%6===0){ n++; const b=new Uint8Array(128); for(let i=0;i<128;i++) b[i]=Math.floor(r()*256); const c=b.slice(), L=1+Math.floor(r()*16), st=Math.floor(r()*(1024-L)); for(let k=0;k<L;k++) if(k===0||k===L-1||r()<.5){ const bit=st+k; c[bit>>3]^=0x80>>(bit&7); } if(R.crc16(c)===R.crc16(b)) missC++; if(R.sum8(c)===R.sum8(b)) missS++; this.b=b; this.c=c; }
    if(this.b){ for(let i=0;i<128;i++){ const x=-2.5+i*.039, bad=this.b[i]!==this.c[i]; slab(g,cam,x,x+.03,-.1,.1,0,.1+this.b[i]/255*.9,bad?RD:'"""+PH+r"""',.9); } }
    txt(g,'blocks '+n+' · CRC missed '+missC+' · checksum missed '+missS,[k2.w*.07,k2.h*.12],'"""+PH+r"""',19); mono(g,'CRC-16 catches every burst of 16 bits or fewer',[k2.w*.07,k2.h*.19],'"""+AM+r"""',15);
    return 'a 128-byte block as bars; the bytes hit by a burst of noise turn red; the counters keep score live'; };""")

sp(n='08', slot=1985, when=1985, who='the 1200-baud modem', mode='beige', slug='twelve-hundred-baud', name='1200 Baud: A Floppy in 51 Minutes', check='R.checkModem()', zoom=1.35,
   blurb="1985 · a 1200 bit/s modem sends each byte as a start bit, 8 data bits and a stop bit (8N1): 10 bits. One 360 KB floppy (368,640 bytes) takes 51.2 minutes of phone time, 25.6 at 2400, if no block is ever resent.",
   eli5="Before fast internet, computers talked over ordinary telephone lines using a box called a modem, which turned computer bits into screechy sounds. A 1200 modem sent 1200 bits every second. But each letter needed 10 bits, not 8: one extra to say 'here comes a letter' and one to say 'that's the end'. So copying one floppy disk took nearly an hour on the phone! The page works out exactly how long: 51.2 minutes.",
   grown="Asynchronous serial framing 8N1: start bit + 8 data bits + stop bit = 10 bit times per byte (Bell 212A/V.22 modems at 1200 bit/s, mid-1980s). 360 KiB = 368,640 bytes → 3,686,400 bits / 1200 = 3,072 s = 51.2 min; at 2400 bit/s 25.6 min; protocol overhead (XMODEM headers, ACKs, resends) adds more. Counting 8 bits per byte gives 40.96 min and is caught. The drawing sends framed bytes down a 3D phone line.",
   draw=r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD('beige')+r""" const cam=Vz(k2,-.45+Math.sin(t*.3)*.2,.4,10,__Z__), sh=(this.f*.03)%1;
    slab(g,cam,-2.7,-2,-.4,.4,0,.5,'#d8ccaa',.95); slab(g,cam,2,2.7,-.4,.4,0,.5,'#d8ccaa',.95); line(g,[cam([-2,0,.25]),cam([2,0,.25])],BK,2);
    for(let k=0;k<4;k++){ const byte=(this.f>>4)+k*37, x0=-1.9+(k+sh)*1.0; const bits=[0,...[0,1,2,3,4,5,6,7].map(i=>(byte>>i)&1),1]; bits.forEach((b,i)=>{ const x=x0+i*.09; if(x>1.95) return; slab(g,cam,x,x+.07,-.08,.08,.25,.25+(b?.35:.05),i===0?RD:i===9?LA:GO,.9); }); }
    const done=Math.min(51.2,this.f/60*0.4); txt(g,'start · 8 data · stop = 10 bits a byte',[k2.w*.07,k2.h*.12],BK,19); mono(g,'360 KB at 1200 bit/s = 51.2 minutes · at 2400: 25.6',[k2.w*.07,k2.h*.19],RD,15);
    return 'framed bytes travel the line between two modems: red start bit, eight gold data bits, blue stop bit'; };""")

sp(n='09', slot=1986, when=1986, who='the floppy disk', mode='beige', slug='floppy-geometry', name='The Floppy: Why 1.44 MB Is 1,440 KiB', check='R.checkFloppy()', zoom=1.4,
   blurb="1986 · a 5¼-inch double-density disk is 2 × 40 × 9 × 512 = 368,640 bytes (360 KiB). The 3½-inch high-density disk is 2 × 80 × 18 × 512 = 1,474,560 bytes, \"1.44 MB\" only in a mixed unit of 1,000 × 1,024: 1,440 KiB, or 1.47 million bytes.",
   eli5="A floppy disk is a thin spinning circle of magnetic plastic, split into rings called tracks, and each ring is cut into slices called sectors, like a pizza. Each slice holds 512 letters. Multiply sides × rings × slices × 512 and you get how much the disk holds. The famous '1.44 megabyte' disk is a funny case: the number only works if you mix two different ways of counting thousands! The page works it out.",
   grown="Geometry: 5.25\" DSDD (IBM PC, 1981 onward): 2 heads × 40 cylinders × 9 sectors × 512 B = 368,640 B = 360 KiB. 3.5\" HD (1.44M format, late 1980s): 2 × 80 × 18 × 512 = 1,474,560 B = 1,440 KiB; the marketing figure 1.44 MB = 1,440 × 1,024 bytes, i.e. a unit of 1,024,000 bytes; in SI megabytes it is 1.47 MB, in MiB 1.41. Dividing by 10⁶ gives 1.47456 and is caught. The drawing spins a disk with its tracks and sectors.",
   draw=r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD('beige')+r""" const cam=Vz(k2,Math.sin(t*.3)*.4,.75,10,__Z__), rot=this.f*.02, lit=Math.floor(this.f/6)%(80*18);
    slab(g,cam,-1.8,1.8,-1.8,1.8,-.06,0,'#2a2a30',.95); slab(g,cam,-.9,.9,1.1,1.8,0,.03,'#c8ccd4',.95);
    for(let tr=0;tr<20;tr++){ const r=.5+tr*.055; for(let s=0;s<18;s++){ const a0=rot+s/18*6.2832, a1=a0+6.2832/18*.9, on=(tr*18+s)===(lit%(20*18)); const P=[]; for(let u=a0;u<=a1;u+=.08) P.push(cam([r*Math.cos(u),r*Math.sin(u),.01])); line(g,P,on?GO:'#7a6a9a',on?4:1.6,on?1:.55); } }
    dot(g,cam([0,0,.02]),8,'#c8ccd4');
    txt(g,'2 sides × 80 tracks × 18 sectors × 512 bytes',[k2.w*.07,k2.h*.12],BK,19); mono(g,'= 1,474,560 bytes = 1,440 KiB = "1.44 MB" (1,000 × 1,024)',[k2.w*.07,k2.h*.19],RD,15);
    return 'a 3½-inch disk with its tracks cut into sectors; the gold sector is the one being read'; };""")

sp(n='10', slot=1987, when=1987, who='dead reckoning', mode='crt', slug='dead-reckoning-netplay', name='Dead Reckoning: Drawing Players Between Packets', check='R.checkDeadReckoning()', zoom=1.35,
   blurb="1987 · with updates only every 250 ms, a player running at 5 units/s round a curve of radius 10 is drawn by extrapolating position + velocity × time. The guess is off by 0.078 units, matching v²Δt²/2r, against 1.25 if the screen just holds the last position: 16 times better.",
   eli5="When you play a game with someone far away, their computer can only tell yours where they are every so often, like a quarter of a second. In between, your computer has to guess. If it guesses 'they're still where they were', they jump around. But if it guesses 'they kept running the same way', it's almost exactly right, even when they're turning a corner. Sailors used the same trick, called dead reckoning, to guess where their ship was. The page measures both guesses.",
   grown="Dead reckoning: between state updates, render p(t) = p₀ + v₀(t − t₀). For uniform circular motion (speed v, radius r), first-order extrapolation over Δt errs by about v²Δt²/(2r) (the sagitta term; exact here 0.078 for v = 5, r = 10, Δt = 0.25), while zero-order hold errs by the chord ≈ vΔt = 1.249. The technique was developed for networked military simulation (SIMNET, 1980s; later DIS) and adopted by online games. Holding the last position is caught. The drawing runs the true path, the extrapolated guesses and the held positions on a 3D arena.",
   draw=r"""let t=0;
  return k2=>{ t+=.004; this.f++; """+HEAD('crt')+r""" const cam=Vz(k2,Math.sin(t*.2)*.3,.85,10,__Z__), r=2.3, w=.012, T=this.f*w, Tp=Math.floor(T/.4)*.4;
    const P=[]; for(let u=0;u<=6.3;u+=.05) P.push(cam([r*Math.cos(u),r*Math.sin(u),0])); line(g,P,'#2f7a64',1.5);
    const p0=[r*Math.cos(Tp),r*Math.sin(Tp)], v0=[-r*Math.sin(Tp),r*Math.cos(Tp)], dt=T-Tp; const guess=[p0[0]+v0[0]*dt,p0[1]+v0[1]*dt], now=[r*Math.cos(T),r*Math.sin(T)];
    line(g,[cam([p0[0],p0[1],0]),cam([guess[0],guess[1],0])],'"""+AM+r"""',3); dot(g,cam([now[0],now[1],.05]),12,'"""+PH+r"""'); dot(g,cam([guess[0],guess[1],.05]),9,'"""+AM+r"""'); dot(g,cam([p0[0],p0[1],.05]),9,RD);
    for(let k=0;k<16;k++){ const a=k*.4; dot(g,cam([r*Math.cos(a),r*Math.sin(a),0]),3,'#5ad09a'); }
    txt(g,'true (green) · extrapolated (amber) · held (red)',[k2.w*.07,k2.h*.12],'"""+PH+r"""',19); mono(g,'error 0.078 vs 1.25 · v²Δt²/2r',[k2.w*.07,k2.h*.19],'"""+AM+r"""',15);
    return 'a player circling an arena; packets arrive at the dots; amber is where dead reckoning draws them, red where a frozen screen would'; };""")

sp(n='11', slot=1988, when=1988, who='Internet Relay Chat', mode='crt', slug='irc-spanning-tree', name='IRC: A Tree of Servers, Every Message Once', check='R.checkIRC()', zoom=1.35,
   blurb="1988 · Internet Relay Chat links servers in a spanning tree; each passes a message to every neighbour except the one it came from. On this 12-server network every server gets it exactly once, across 11 links (servers − 1). One extra link makes a loop and copies circle back.",
   eli5="Chat rooms on the early internet ran on lots of computers called servers, each passing messages to its neighbours. They were joined like the branches of a tree: no loops. That way, when you type 'hello', it travels out along the branches and reaches every server exactly once. If there were a loop, your 'hello' would go round and round and arrive twice, three times, forever! The page sends a message through 12 servers and counts.",
   grown="IRC (Jarkko Oikarinen, 1988): servers form an acyclic network (a spanning tree); a message received from link L is forwarded on all other links, so it crosses each link exactly once and reaches each of n servers once, n − 1 link crossings (11 for n = 12). Adding the edge (7,8) creates a cycle; naive flooding then delivers duplicates (here all 12 servers see the message more than once) and is caught. Netsplits occur when a tree link fails, partitioning the network. The drawing pulses a message through the 3D tree.",
   draw=r"""let t=0; const E=R.TREE; const POS=[]; { const lev=[0,1,1,2,2,2,2,3,3,3,3,3]; const cnt={}; for(let i=0;i<12;i++){ const L=lev[i]; cnt[L]=(cnt[L]||0)+1; } const seen={}; for(let i=0;i<12;i++){ const L=lev[i]; seen[L]=(seen[L]||0)+1; const n=cnt[L], a=(seen[L]-.5)/n*6.2832; POS.push([L*.6*Math.cos(a),L*.6*Math.sin(a),1.2-L*.55]); } }
  return k2=>{ t+=.004; this.f++; """+HEAD('crt')+r""" const cam=Vz(k2,t*.3,.45,10,__Z__), ph=(this.f%120)/30, depth=[0,1,1,2,2,2,2,3,3,3,3,3];
    for(const [a,b] of E) line(g,[cam(POS[a]),cam(POS[b])],'#3fae86',2);
    line(g,[cam(POS[7]),cam(POS[8])],RD,1.5,.35);
    POS.forEach((p,i)=>{ const on=depth[i]<=ph; slab(g,cam,p[0]-.12,p[0]+.12,p[1]-.12,p[1]+.12,p[2]-.1,p[2]+.1,on?'"""+PH+r"""':'#1f4a40',.95); });
    txt(g,'12 servers · 11 links · each server hears it once',[k2.w*.07,k2.h*.12],'"""+PH+r"""',19); mono(g,'add the faint red link and copies loop back',[k2.w*.07,k2.h*.19],'"""+AM+r"""',15);
    return 'a message spreads down the server tree level by level; the faint red link is the loop IRC forbids'; };""")

sp(n='12', slot=1989, when=1989, who='the 80486', mode='beige', slug='transistor-doubling', name='29,000 to 1.2 Million: The Doubling', check='R.checkTransistors()', zoom=1.35,
   blurb="1989 · the 8088 (1979) had about 29,000 transistors and the 80486 (1989) about 1.2 million: 41.4 times as many in ten years, a doubling every 1.86 years, close to the two years Moore's 1975 forecast gave.",
   eli5="A computer chip is made of tiny switches called transistors. The chip in the first IBM PC had about 29,000 of them. Just ten years later, a new chip had 1.2 million! That's like going from a small town to a huge city in ten years. If you work it out, the number doubled about every 1.86 years, very close to what an engineer named Gordon Moore predicted. The page does the sum.",
   grown="Intel 8088 (1979): ≈29,000 transistors; 80286 (1982): ≈134,000; 80386 (1985): ≈275,000; 80486 (1989): ≈1.2 million. Doubling time over 1979–1989 = 10·ln2 / ln(1.2e6/29,000) = 1.86 years; Moore's 1975 revision forecast doubling about every two years. Using a 5-year span gives 0.93 years and is caught. The drawing raises each chip as a 3D bar on a log scale with the doubling line.",
   draw=r"""let t=0; const CH=[['8088',1979,29000],['80286',1982,134000],['80386',1985,275000],['80486',1989,1200000]];
  return k2=>{ t+=.004; this.f++; """+HEAD('beige')+r""" const cam=Vz(k2,-.5+Math.sin(t*.3)*.25,.4,10,__Z__), X=y=>-2.2+(y-1979)*.44, Z=n=>-1.2+(Math.log10(n)-4)*1.2, k=Math.min(4,1+Math.floor(this.f/60)%5);
    axes(g,cam,-2.4,2.4,-1.2,1.5); CH.slice(0,k).forEach(([nm,y,n])=>{ slab(g,cam,X(y)-.18,X(y)+.18,-.18,.18,-1.2,Z(n),y===1989?RD:LA,.92); mono(g,nm,cam([X(y)-.2,0,Z(n)+.1]),BK,13); });
    const L=[]; for(let y=1979;y<=1989;y+=.25) L.push(cam([X(y),0,Z(29000*2**((y-1979)/1.86))])); line(g,L,GO,2.5);
    txt(g,'29,000 → 1.2 million transistors in ten years',[k2.w*.07,k2.h*.12],BK,19); mono(g,'doubling every 1.86 years (log scale)',[k2.w*.07,k2.h*.19],RD,15);
    return 'four Intel chips on a logarithmic height scale; the gold line doubles every 1.86 years and runs through them'; };""")

sp(n='13', slot=1994, when=1994, who='early web search', mode='crt', slug='tf-idf-search', name='Early Web Search: Rare Words Count More', check='R.checkTFIDF()', zoom=1.35,
   blurb="1994 · scoring \"the modem\" by term frequency × inverse document frequency, log(6/df), makes \"the\" (in 5 of 6 documents) worth almost nothing and \"modem\" (in 2) worth a lot, so the page about modem speeds ranks first; raw counts hand first place to the page that just says \"the\" a lot.",
   eli5="When the World Wide Web was new, people built search engines to find pages. If you search 'the modem', you want pages about modems, but the word 'the' is everywhere! So the search engine gives each word a score: words that appear in almost every page, like 'the', count for nearly nothing, and rare words, like 'modem', count a lot. The page tries both ways and shows that only the clever way finds the modem page.",
   grown="TF-IDF (Spärck Jones's inverse document frequency, 1972; Salton's vector-space retrieval): score(d, q) = Σ_{w∈q} tf(w, d) · log(N / df(w)). Corpus of N = 6 documents; 'the' occurs in 5 (idf = log 1.2 ≈ 0.18), 'modem' in 2 (idf = log 3 ≈ 1.10). The modem-speeds document scores 0.183 and ranks first; with raw tf alone the document dense in 'the' wins (caught). Web crawlers and full-text indexes of 1993–94 ranked by such word statistics before link analysis. The drawing stands six documents as cards with their score bars.",
   draw=r"""let t=0; const A=R.rank('the modem',true), B=R.rank('the modem',false);
  return k2=>{ t+=.004; this.f++; """+HEAD('crt')+r""" const cam=Vz(k2,-.45+Math.sin(t*.3)*.2,.45,10,__Z__), useIdf=(Math.floor(this.f/240)%2)===0, Rk=useIdf?A:B, mx=Math.max(...Rk.map(r=>r.s));
    Rk.forEach((r,j)=>{ const x=-2.2+r.i*.85; fill(g,[cam([x,0,-1.2]),cam([x+.6,0,-1.2]),cam([x+.6,0,-.3]),cam([x,0,-.3])],'#0d2a24',.8,'"""+PH+r"""'); mono(g,'doc '+(r.i+1),cam([x+.05,0,-1.1]),'"""+PH+r"""',12);
      slab(g,cam,x+.1,x+.5,-.15,.15,-.3,-.3+r.s/mx*1.6,j===0?'"""+AM+r"""':'"""+PH+r"""',.9); });
    txt(g,useIdf?'TF × IDF: doc 2 (modem speeds) wins':'raw counts: doc 5 ("the the") wins',[k2.w*.07,k2.h*.12],'"""+PH+r"""',19); mono(g,'idf(the) = log(6/5) = 0.18 · idf(modem) = log(6/2) = 1.10',[k2.w*.07,k2.h*.19],'"""+AM+r"""',15);
    return 'six documents with their scores for "the modem"; the view switches between rare-word weighting and plain counting'; };""")

sp(n='14', slot=None, when=None, who='all thirteen', mode='crt', slug='small-world-network', name='Small World, and the Ledger', check='R.checkAll(U)', zoom=1.5,
   blurb="200 machines in a ring, each linked to its 3 nearest on either side, are 17.1 hops apart on average. Rewire just 5% of links at random and the average falls to 5.2 (×0.30), while neighbourhoods stay 86% as interlinked. The plain ring is the control. Then a blind colony, and the ledger.",
   eli5="Imagine 200 computers in a big circle, each one only able to call its close neighbours. To send a message across the circle, it has to hop from neighbour to neighbour, about 17 hops. Now let just a few computers, 1 in 20 links, call someone random far away instead. Suddenly almost every message gets there in about 5 hops! And everyone still knows their neighbours just as well. That's a 'small world', and it's why rumours, messages and networks can spread so fast. Then, like always, the page re-checks every page this world has ever built.",
   grown="Watts–Strogatz (1998): ring lattice N = 200, k = 6 (3 each side); rewire each edge with probability p. p = 0.05: mean shortest path L = 5.2 vs 17.1 for the ring (×0.30), clustering C = 0.52 vs 0.60 (86% kept): short paths with high clustering, the small-world regime. p = 0 (control): unchanged ring, caught as no small world. Then the thirteen checks, a blind colony rejected, and the cumulative ledger below. The drawing shows the ring in 3D with the rewired shortcuts glowing.",
   draw=r"""let t=0; const N=200, A=R.ws(N,6,.05,3), res=R.lastAll||R.CHECKS.map(()=>({ok:true}));
  return k2=>{ t+=.004; this.f++; """+HEAD('crt')+r""" const cam=Vz(k2,t*.25,.7,10,__Z__), P=i=>{ const a=i/N*6.2832; return [1.8*Math.cos(a),1.8*Math.sin(a),.15*Math.sin(a*6+t*3)]; };
    for(let i=0;i<N;i++) for(const j of A[i]) if(j>i){ const d=Math.min(Math.abs(i-j),N-Math.abs(i-j)); const far=d>3; const pi=P(i), pj=P(j), mid=[(pi[0]+pj[0])/2,(pi[1]+pj[1])/2,.25+d/N*1.6]; const Q=far?[0,.25,.5,.75,1].map(u=>cam([(1-u)*(1-u)*pi[0]+2*u*(1-u)*mid[0]+u*u*pj[0],(1-u)*(1-u)*pi[1]+2*u*(1-u)*mid[1]+u*u*pj[1],(1-u)*(1-u)*pi[2]+2*u*(1-u)*mid[2]+u*u*pj[2]])):[cam(pi),cam(pj)]; line(g,Q,far?'"""+AM+r"""':'#2f8a6a',far?1.6:1,far?.9:.6); }
    for(let i=0;i<N;i++) dot(g,cam(P(i)),2.4,'"""+PH+r"""');
    txt(g,'a ring with 5% of links rewired: 17.1 hops → 5.2',[k2.w*.07,k2.h*.12],'"""+PH+r"""',19);
    for(let i=0;i<13;i++){ const xx=k2.w*.05+i*k2.w*.07; g.fillStyle=res[i].ok?'"""+PH+r"""':'#777'; g.fillRect(xx,k2.h*.93,k2.w*.06,7); }
    return '200 machines in a ring; amber arcs are the few rewired long links that shrink the world · green tiles: the thirteen pages, re-proved · the ledger of every batch is below'; };""")

for s in S: s['draw'] = INK + s['draw'].replace('__Z__', str(s['zoom']))
ART = ART.replace("const P={wood:","const P={crt:['#3fd88a','#0f5a4a','#06231d'],beige:['#efe5c8','#b3a582','#3a3020'],wood:")
ART = ART.replace("||kind==='stone'||kind==='wood'){","||kind==='stone'||kind==='wood'||kind==='crt'||kind==='beige'){")
assert "crt:['#3fd88a'" in ART and "kind==='crt'" in ART

def slot_svg(slot, when, who):
    W=620; H=96; x0=40; x1=W-40; xs=lambda y: x0+(y-1975)/21*(x1-x0)
    s=['<svg class="nest" viewBox="0 0 %d %d" role="img" aria-label="%s">'%(W,H,('the Mutiny years, 1977 to 1994' if slot is None else '%s, %d'%(who,int(when))))]
    s.append('<rect x="%d" y="40" width="%d" height="14" fill="#0b3a33"/>'%(x0-6,x1-x0+12))
    for y in range(1975,1997):
        x=xs(y); s.append('<rect x="%.1f" y="40" width="1.5" height="%d" fill="#3fae86"/>'%(x-0.75, 14 if y%5==0 else 6))
    for y in SLOTS:
        x=xs(y); on=(slot is None) or (y==slot)
        s.append('<rect x="%.1f" y="%d" width="3" height="%d" fill="%s"/>'%(x-1.5,30 if on else 36,(30 if on else 22),'#ffb347' if on else '#8dffb8'))
    if slot is not None:
        x=xs(slot); s.append('<text x="%.1f" y="24" font-size="13" font-family="Courier New,monospace" font-weight="700" text-anchor="middle" fill="#b5321a">%d</text>'%(min(max(x,60),W-60),int(when)))
        s.append('<text x="%d" y="88" font-size="13" font-family="Courier New,monospace" font-weight="700" text-anchor="middle" fill="#0b3a33">%s</text>'%(W//2,who))
    else: s.append('<text x="%d" y="88" font-size="13" font-family="Courier New,monospace" font-weight="700" text-anchor="middle" fill="#0b3a33">thirteen machines and ideas, 1977 → 1994</text>'%(W//2))
    s.append('<text x="%d" y="52" font-size="10" font-family="Courier New,monospace" fill="#8dffb8">1975</text><text x="%d" y="52" font-size="10" font-family="Courier New,monospace" fill="#8dffb8" text-anchor="end">1996</text>'%(x0-2,x1+2))
    s.append('</svg>'); return ''.join(s)
