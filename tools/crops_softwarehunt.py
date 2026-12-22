import sys; sys.path.insert(0,'/Users/adil/adil-portfolio-site/tools')
from crop import *
P='softwarehunt'; F=files(P)
C=[
(1,(51,504,749,994),'hero','jpeg',1800),
(3,(51,332,749,766),'about','jpeg',1800),
(4,(412,80,749,445),'monitor','jpeg',1200),
(7,(53,384,212,563),'flow1','jpeg',700),
(7,(231,384,390,563),'flow2','jpeg',700),
(7,(409,384,568,563),'flow3','jpeg',700),
(7,(587,384,746,563),'flow4','jpeg',700),
(11,(51,229,749,685),'tablet','jpeg',1800),
(13,(50,73,577,548),'find','png',1400),
(14,(452,114,800,397),'split-home','png',1200),
(17,(50,73,577,548),'compare','png',1400),
(18,(451,92,800,471),'split-compare','png',1200),
(19,(51,222,389,473),'persona-list','jpeg',1200),
(19,(411,222,749,473),'persona-table','jpeg',1200),
(21,(50,73,577,457),'admin','png',1400),
(24,(451,103,800,460),'split-nav','png',1200),
(23,(69,590,376,728),'bento-cards','png',1000),
(23,(425,590,731,728),'bento-rows','png',1000),
(26,(51,208,750,615),'pagewall','png',1600),
(28,(0,0,800,474),'next-cover','jpeg',1200),
]
for k,box,name,fmt,mw in C:
    print(name,crop(P,k,box,name,fmt,82,mw,F))
