import csv,io,os,math,sys
R='GameData_Seed/'
def w(p,rows):
    raw=open(R+p,'rb').read() if os.path.exists(R+p) else b''
    b=io.StringIO(); csv.writer(b,lineterminator='\r\n' if b'\r\n' in raw else '\n').writerows(rows)
    d=b.getvalue().encode()
    if raw.startswith(b'\xef\xbb\xbf'): d=b'\xef\xbb\xbf'+d
    os.makedirs(os.path.dirname(R+p),exist_ok=True); open(R+p,'wb').write(d)
def r(p): return list(csv.reader(io.StringIO(open(R+p,encoding='utf-8-sig').read())))
SK=['Skill','SkillArt','Cooldown','Power','Count','Size']; ST=['SkillKind!','string!','float!','float!','int!','float!']
I={1:('Meteor','fx_comet',2.2,2.2,1,.9),2:('Zone','fx_frost',4.5,.35,1,1.3),3:('Bolt','fx_bolt',2.6,2.2,2,1),4:('Fan','egg',2.4,.6,7,.25),5:('Lance','fx_lance',2.8,2.4,1,.55),6:('Bomb','fx_bomb',2.8,3,1,1.3),7:('Zone','fx_puddle',4,0.36,1,1.2),8:('Homing','fx_feather',2.4,1.1,3,.35)}
C={1:('Meteor','volcanoegg',2.6,3.3,4,1.5),2:('Bolt','plasmaegg',1.8,3.2,6,1),3:('Lance','cometegg',1.8,2.6,3,1),4:('Zone','fx_frost',4,0.6,2,2),5:('Meteor','glacieregg',3,5.8,2,2),6:('Fan','shotgunegg',1.6,0.8,14,.3),7:('Bomb','clusteregg',2.2,2.2,5,1.3),8:('Zone','fx_puddle',3.6,0.85,3,2),9:('Bolt','venomegg',2,3.6,5,1),10:('Bolt','stormegg',1.6,5.4,4,1),11:('Tornado','fx_tornado',3.6,.9,2,1.2)}
DI={1:'불덩이가 떨어지고 적이 불탄다',2:'서리밭이 깔려 적이 느려진다',3:'번개가 치고 옆으로 튄다',4:'알이 부채꼴로 퍼진다',5:'금화살이 줄줄이 꿰뚫는다',6:'폭탄 알을 던져 터뜨린다',7:'독웅덩이가 생기고 독이 번진다',8:'깃털이 적을 쫓아가 밀친다'}
DC={1:'용암 알이 비처럼 쏟아진다',2:'불타는 번개가 여섯에게 튄다',3:'혜성이 모두 꿰뚫고 불길을 남긴다',4:'눈보라가 넓게 얼린다',5:'빙산이 떨어져 모두 얼린다',6:'알 열네 발이 한꺼번에 쏟아진다',7:'폭탄 다섯이 연달아 터진다',8:'독구름이 밭을 뒤덮는다',9:'번개가 독을 옮긴다',10:'하늘에서 번개가 쉬지 않고 친다',11:'회오리가 적을 휩쓸어 날린다'}
def eggs(p,tab,desc):
    a=r(p); h=a[0]
    drop=[i for i,n in enumerate(h) if n in SK+['Sky']]
    out=[]
    for n,row in enumerate(a):
        row=[x for i,x in enumerate(row) if i not in drop]
        if n>1: row[2]=desc[int(row[0])]
        t=tab.get(int(row[0])) if n>1 else None
        out.append(row+(SK if n==0 else ST if n==1 else [t[0],'Art/'+t[1],*t[2:]]))
    w(p,out)
eggs('Battle/IngredientData.csv',I,DI); eggs('Battle/ComboData.csv',C,DC)
K0,K1=float(os.environ.get('K0',1.6)),float(os.environ.get('K1',3.3))
CH=[
('여우 숲','fox','boar','fox','battlebg','여우 대장 폭스','여우 행동대장',[0,0,3,1,2],
 '오늘 저녁은 치킨이다!',['닭 냄새가 솔솔 나는데?','꼬리 살랑, 이빨 번쩍!','얌전히 바구니로 들어와!'],
 '폭스는 꼬리를 말고 도망쳤다. 번개 맞은 닭은 만만치 않다!',['여우가 꼬리를 말고 달아났다','숲이 다시 조용해졌다','바구니만 덩그러니 남았다']),
('너구리 굴','raccoon','bat','raccoon','bg_den','너구리 두목 밴디','알 도둑 너구리',[2,0,3,2,1],
 '꼬꼬댁 소리만 들어도 군침이 돈다니까!',['알은 내가 맡아 줄게, 영원히!','쉿, 여긴 우리 굴이야','주머니가 아직 비었거든?'],
 '밴디의 소굴이 무너졌다. 알 도둑은 이제 없다!',['훔친 알을 되찾았다','굴 하나가 텅 비었다','도둑의 주머니를 탈탈 털었다']),
('뱀 늪','snake','toad','snake','bg_swamp','독사 시스','늪지기 뱀',[1,4,0,1,3],
 '쉬이익... 알부터 삼켜 주마',['통째로 꿀꺽하는 게 내 특기지','발밑을 조심하라고, 쉬익','늪은 한번 빠지면 못 나가'],
 '시스는 꽁무니를 빼며 늪으로 숨었다',['뱀이 스르르 물러났다','늪의 거품이 가라앉았다','꼬인 뱀은 풀어 주고 왔다']),
('매 절벽','hawk','crow','hawk','bg_cliff','매 장군 호크','절벽 정찰매',[2,3,1,2,0],
 '하늘은 내 구역이다!',['날지도 못하는 새가 어딜!','위에서 다 보고 있었다','발톱을 막 갈고 오는 길이야'],
 '호크의 날개가 번개에 그을렸다. 하늘도 닭의 것!',['깃털만 우수수 떨어졌다','절벽 위로 해가 떴다','정찰매가 길을 잃었다']),
('곰의 산','boar','bear','bear','bg_mountain','곰 대왕 베어','산길 막는 곰',[4,0,2,4,3],
 '내 배고픔은 끝이 없다!!',['꿀보다 닭이지!','겨울잠 자기 전에 야식 좀 먹자','이 산은 통행료가 알 열 개다'],
 '베어마저 쓰러졌다! 산이 조용해졌다',['곰이 배를 두드리며 돌아갔다','통행료는 번개로 냈다','산길이 뻥 뚫렸다']),
('늑대 달밤','wolf','bat','wolfking','bg_moon','늑대 왕 파우','달밤의 늑대',[2,1,3,2,4],
 '아우우~ 달빛 아래 닭죽이다!',['달이 밝으니 사냥하기 좋군','무리의 배를 채울 시간이다','도망칠수록 더 맛있어지지'],
 '파우의 왕관이 굴러떨어졌다. 달이 다시 환하다!',['울음소리가 멀어졌다','늑대 무리가 흩어졌다','달빛이 농장을 비춘다']),
('악어 강','croc','turtle','croc','bg_river','악어 사장 크로','강가의 악어',[4,1,0,3,4],
 '입이 크면 알도 크게 먹지!',['강을 건너려면 내 입을 지나야지','이빨이 몇 갠지 세어 볼래?','물 좋은 데서 쉬다 가, 영원히'],
 '크로는 강물에 풍덩! 악어 눈물만 남았다.',['악어가 물속으로 사라졌다','강물이 맑아졌다','이빨 하나를 두고 갔다']),
('부엉이 밤숲','owl','ghost','owl','bg_night','부엉이 박사 우르','밤눈 밝은 부엉이',[1,3,2,1,2],
 '누구냐... 후... 야식이냐?',['잠 못 드는 밤엔 닭이 최고지','내 논문 주제는 바로 너다','후우... 발소리가 다 들려'],
 '우르가 눈을 질끈 감았다. 이제 밤도 안전하다!',['부엉이가 꾸벅꾸벅 졸기 시작했다','유령들이 이불 속으로 숨었다','숲에 불빛이 하나 켜졌다']),
('황금 골짜기','slime','mole','slime','bg_gold','황금 슬라임 왕','반짝이 슬라임',[3,4,1,3,2],
 '반짝이는 건 전부 내 거야!',['황금알도 낳을 수 있다며?','끈적끈적하게 안아 줄게','금화는 못 준다, 절대로'],
 '슬라임 왕이 금화를 쏟고 납작해졌다!',['금화가 짤랑짤랑 굴러왔다','두더지가 땅속으로 숨었다','골짜기가 반짝인다']),
('치킨 공장','pan','bucket','chef','bg_factory','치킨집 사장 프라이','튀김 반죽 알바생',[2,4,3,1,4],
 '튀김옷은 입혔다! 이제 너만 튀겨지면 돼!',['주문이 밀렸다고, 어서 와!','양념 반, 너 반!','기름 온도 딱 좋다!'],
 '프라이 사장의 가게가 폐업했다! 닭들은 이제 자유다!',['주문 하나가 취소됐다','기름이 식어 버렸다','알바생이 조퇴했다']),
]
CO=float(os.environ.get('CO',60)); CO=int(CO); KS=float(os.environ.get('KS',.05)); BO=float(os.environ.get('BO',16)); G=float(os.environ.get('G',1.55))
def rate(f): return 1+.1*(f-1)
def power(h,f,g): return (1+.35*(h-1))*(1+.03*g*1.3)*(.5*rate(f)+.5*rate(f)**.5)
h=f=1;g=1;gold=0;P=[]
LL=[]
rows=[['Id','HealthMultiplier','GoldPerKill','ClearBonus','Name','BossName','Taunt','ClearLine','MinionArt','StrongArt','BossArt','BackArt','Style','Waves','Summon'],
['int!','float!','int!','int!','string!','string!','string!','string!','string!','string!','string!','string!','int','int!','int']]
rew=[['Id','Tickets','CoreChance','CoreGrade'],['int!','int!','float!','int!']]
base=power(1,1,1)
for s in range(1,101):
    c=(s-1)//10; n=(s-1)%10+1; big=n==10
    name,m,e,b,bg,bn,en,sty,t,ts,cl,cs=CH[c]
    waves=8 if big else min(7,5+(s-1)//4)
    gpk=1+(s-1)//8; bonus=100+40*s+(20*s if big else 0)
    P.append(power(h,f,g)/base)
    LL.append(f'{s},{h},{f},{int(g)}')
    k=K0+(K1-K0)*min(1,(s-1)/45)+max(0,s-45)*KS
    saw=(1.0 if big else .9+.02*(n-1))*(.85 if 46<=s<=50 else 1)
    ramp=min(1,(s+3)/12) if s<9 else 1
    hp=max(1,round(P[-1]*k*saw*ramp*1.15**(8-waves),2))
    art=lambda a:'Art/'+a
    minion,strong=(m,e) if n%2 or n==10 else (e,m)
    if s==1: strong='fox'; minion='fox'
    rows.append([s,hp,gpk,bonus,name,bn if big else en,t if big else ts[(n-1)%3],cl if big else cs[(n-1)%3],art(minion),art(strong),art(b if big else ('chef' if False else (m if c!=4 else 'bear'))),art(bg),0 if s<=2 else sty[(n-1)%5],waves,0 if s<5 else (3 if big else 1+(c>=4))])
    rew.append([s,3+s//8+(4 if big else 0),1 if big else .2,min(4,1+c//3)])
    kills=sum(8+5*i for i in range(1,waves+1))
    gold+=(kills*1.4+30)*gpk*1.15+bonus+20*s
    g=min(30,1+s*.28)
    spend=True
    while spend:
        spend=False
        lvl,which=min((h,0),(f+.5,1))
        L=int(lvl)
        if L<30 and gold>=CO*L*L*1.45:
            gold-=CO*L*L*1.45; spend=True
            if which==0:h+=1
            else:f+=1
    if s in(1,2,3,5,10,20,30,40,50,60,70,80,90,100): print(s,'hp',hp,'house',h,'feed',f,'P',round(P[-1],1),'waves',waves)
w('Battle/StageData.csv',rows); w('Dungeon/StageRewardData.csv',rew)
a=r('Constant/ConstantData.csv'); new={'MaxLevel':30,'UpgradeCost':CO,'AdGoldPerStage':50,'EnemyHp':11,'EnemyHpGrowth':G,'BossHpMultiplier':BO}
LV=open('Temp/levels.csv','w'); LV.write('\n'.join(LL)); LV.close()
w('Constant/ConstantData.csv',[[x[0],new.get(x[0],x[1]),x[2]] for x in a if x[0] not in('WavesPerStage','SkyInterval','StartCards','ComebackPerLoss','ComebackMax')]+[['StartCards',2,'전투 시작 때 고르는 카드 수'],['ComebackPerLoss',0.1,'같은 스테이지에서 질 때마다 줄어드는 적 체력'],['ComebackMax',0.5,'줄어드는 적 체력 상한']])
a=r('Dungeon/DungeonData.csv'); u=a[0].index('UnlockStage')
for x,v in zip(a[2:],(4,7,11)): x[u]=v; x[a[0].index('MaxTier')]=15
w('Dungeon/DungeonData.csv',a)
w('Shop/ProductData.csv',[['Id','ProductId','Name','Description','IconPath','Consumable','GoldTimes','Stamina','Tickets','Cores','CoreGrade'],
['int!','string!','string!','string!','string!','int','int','int','int','int','int'],
[1,'remove_ads','광고 제거','광고 없이 보상 + 매 판 번개 축복','Art/ui_shop',0,0,0,0,0,0],
[2,'gold_pack','골드 주머니','골드 {0}','Art/ui_pack_gold',1,30,0,0,0,0],
[3,'energy_pack','번개 음료','행동력 60','Art/ui_pack_energy',1,0,60,0,0,0],
[4,'ticket_pack','강화권 묶음','부위마다 10장','Art/ui_pack_ticket',1,0,0,10,0,0],
[5,'core_pack','코어 상자','부위마다 희귀 코어 1개','Art/ui_pack_core',1,0,0,0,1,3]])
