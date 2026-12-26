import sys,json,re
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if l.strip()]
FAITH={'Robert Madu','T.D. Jakes','Steven Furtick','Priscilla Shirer','Sarah Jakes Roberts','Christine Caine','Craig Groeschel','Levi Lusko','Joyce Meyer','Tony Evans'}
EXPL_SP={'David Goggins','CT Fletcher','Andy Frisella','Coach Pain','Tim Grover','Jocko Willink','Tim Grover and Kobe Bryant'}
SP={
'David Goggins':'badass determined getitdone stuck','CT Fletcher':'badass hyped determined','Andy Frisella':'getitdone procrastinating badass',
'Coach Pain':'hyped determined getitdone','Tim Grover':'badass determined challenged','Tim Grover and Kobe Bryant':'badass determined hyped',
'Jocko Willink':'procrastinating getitdone stuck','Eric Thomas':'hyped determined getitdone challenged','Les Brown':'stuck defeated lowconf hyped',
'Oprah Winfrey':'lost grateful fresh lowconf','Lisa Nichols':'lowconf sad fresh','Mel Robbins':'procrastinating anxious stuck',
'Tony Robbins':'stuck overwhelmed fresh','Ed Mylett':'determined lowconf hyped','Inky Johnson':'defeated grateful determined sad',
'Denzel Washington':'lowconf determined lost','Kobe Bryant':'badass determined getitdone hyped','Jim Carrey':'lost anxious fresh',
'Michelle Obama':'lowconf determined','Viola Davis':'lowconf sad grateful','Matthew McConaughey':'lost grateful fresh',
'Arnold Schwarzenegger':'determined excited fresh','Ben Lionel Scott':'defeated determined stuck','Fearless Motivation':'challenged determined defeated',
'Various speakers':'hyped determined getitdone','Will Smith':'anxious excited fresh','Serena Williams':'badass lowconf','Serena Williams and Maya Angelou':'lowconf badass sad',
'Steve Harvey':'stuck excited fresh','Jim Rohn':'procrastinating getitdone lost','Chadd Wright':'defeated burntout determined','Jesse Itzler':'excited fresh',
'Simone Biles':'anxious burntout lowconf','Brené Brown':'lowconf sad anxious','Nick Saban':'challenged determined','Billy Alsbrooks':'hyped stuck defeated',
'Jordan Peterson':'procrastinating lost getitdone','William Hollis':'procrastinating getitdone','Muhammad Ali':'badass hyped lowconf',
'Deion Sanders':'badass lowconf excited','Simon Sinek':'lost stuck','Jay Shetty':'overwhelmed stressed anxious lost','Dwayne Johnson':'determined hyped excited',
'Abby Wambach':'badass hyped lowconf','Andy Henriquez':'defeated stuck','Shawn Harper':'lowconf determined','Eddie Pinero':'anxious challenged',
'Robert Madu':'stressed lost','T.D. Jakes':'lowconf lost','Steven Furtick':'anxious challenged','Priscilla Shirer':'lost sad','Sarah Jakes Roberts':'anxious lowconf',
'Christine Caine':'challenged burntout','Craig Groeschel':'stuck fresh','Levi Lusko':'sad','Joyce Meyer':'burntout sad','Tony Evans':'challenged defeated',
}
KW=[(r'disciplin','procrastinating getitdone'),(r'fear','anxious'),(r'quit|give up','defeated burntout'),(r'hungry','hyped determined'),(r'focus','overwhelmed getitdone'),
(r'reset|restart|starting over|change|start your day|morning','fresh'),(r'believ|enough|confiden|identity|imperfection|value yourself','lowconf'),
(r'pain|hard|tough|fire|challenge','challenged'),(r'peace|pressure','stressed'),(r'lonely|unfair|difficult|hope','sad'),(r'purpose|path','lost'),
(r'\bwin\b|champion|unstoppable','hyped'),(r'possible|dream','excited'),(r'consistent|get it done|outwork|obsess','getitdone'),(r'mentally tough|relentless','badass'),
(r'happen|grateful|yearn','grateful')]
QUICK_CH={'Motiversity','Ben Lionel Motivation','Ben Lionel Scott','Team Fearless','Goalcast','Be Visionary','MotivationHub','Coach Pain','Motivation2Grind','Mind Motivation Coaching',
'Empower Minds','Motivation United','YT Motivation Hub','Alpha Motivation','Weekly Motivation','Motiversity','MotiversityWomen','Gainsthetics Motivation','Menace Motivation','Meech','Rewsoul',
'Searching Lives','T-UP Motivation','The Dailyer Me','Royal Avira','Inspire With Selva','Motivate 365','Hustle Mindsets','Inspired Life HQ','The Champion\'s Mindset','Storytelling Phoenix',
'Dissolve Matrix','MotivTalk','Outcast Motivation','Motivation Mentors','Success Library','BettermentTrail','Eddie Pinero','Motivation Madness','ZindaStudios','Extreme Mindset','Minority Media','The Art Of Personal Growth','Billy Alsbrooks','VeeroesQuotes','Kendrick Hudson','Boost Your Life','Alpha Mentors','Francis Kumah','Sport Trending','DJ Lil Walt','Actualized Wisdom','Know Your Brain'}
LONG=re.compile(r'hour|full talk|commencement|20 minutes|keynote|houston|special olympics|believing|laureus|jimmy fallon|greatest hits|20 minutes',re.I)
out=[]
for r in rows:
  yt,title,sp,ch=r[:4]
  k='f' if sp in FAITH else 'c'
  moods=SP.get(sp,'hyped determined').split()
  t=title.lower()
  for pat,ms in KW:
    if re.search(pat,t):
      for m in ms.split():
        if m not in moods: moods.insert(0,m)
  moods=moods[:4]
  if k=='f': ln='s'
  elif LONG.search(title) or LONG.search(ch): ln='t'
  elif ch in QUICK_CH: ln='q'
  else: ln='t'
  e = 'e' if (sp in EXPL_SP or re.search(r'F\*CK|\bMF\b|SUPPOSED TO BE HARD|LOCK THE',title) or (sp=='Various speakers' and ch=='Motiversity')) else ''
  # pretty title: Title Case for ALL CAPS titles
  if title.isupper() or sum(c.isupper() for c in title)>0.6*sum(c.isalpha() for c in title):
    small={'a','an','and','the','of','to','in','on','for','at','by','or'}
    words=title.lower().split(' ')
    title=' '.join(w if (i>0 and w in small) else (w[:1].upper()+w[1:]) for i,w in enumerate(words))
    title=title.replace('F*ck','F*ck').replace(' Mf',' MF').replace("It's","It's").replace(' I ',' I ').replace('Isymfs','ISYMFS').replace(' 2.0',' 2.0').replace('Don\'t','Don\'t')
    title=re.sub(r"\bi\b","I",title); title=re.sub(r"\bi'm\b","I'm",title,flags=re.I); title=re.sub(r"\bmf\b","MF",title,flags=re.I)
  out.append([yt,title,sp,ch,k,ln,' '.join(moods),e])
print(',\n'.join(' '+json.dumps(o,ensure_ascii=False) for o in out))
