#!/usr/bin/env python3
# The Plate ledger (Core 052) over every history of the Act I-III choices: who gets the "8 Plates lost" game over?
import itertools, collections
base=5   # Zap, Insect, Earth, Mind, Iron: always lost
tot=collections.Counter(); dead=collections.Counter(); ex=[]
for t,sq,m,b,s,st in itertools.product(['turned_in','deal'],['hold','rush'],['strike','convoy','third'],['turn_in','cover','let_cross'],['gates','vault'],['astrid','mediate','hollis']):
    for f in (['reid'] if b=='cover' else ['save','stop']):
        lost=base+(t=='turned_in')+(b=='let_cross')+(s=='gates')+(f=='save')+(m!='third')
        ppl=(sq=='hold')+(s=='gates')+(f in('save','reid'))
        tot[ppl]+=1
        if lost>=8: dead[ppl]+=1
        if (t,sq,m,b,s,f)==('deal','hold','strike','turn_in','gates','save') and st=='astrid': print('kind to everyone, honest on the bridge:',lost,'lost -> game over' if lost>=8 else lost)
        if (t,sq,m,b,s,f)==('turned_in','rush','convoy','turn_in','vault','stop') and st=='hollis': print('obeys everyone, always picks the Plate:',lost,'lost')
print('histories',sum(tot.values()),'game over',sum(dead.values()),f'{100*sum(dead.values())/sum(tot.values()):.0f}%')
for k in range(4): print(k,'of 3 answers for people ->',f'{100*dead[k]/tot[k]:.0f}% end in the game over')
