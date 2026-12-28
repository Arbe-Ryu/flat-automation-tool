# Values transcribed from size_chart_italian_donna_uomo.pdf (pdftotext -layout, cross-checked with page images)
WSZ=[38,40,42,44,46,48,50,52,54,56,58,60,62]
W={ # key: (it, ko, en, values)
'altezza':('Altezza','키','Height',[158,162,165,168,170,172,173,175,176,177,178,179,180]),
'taglia':('Semi torace = taglia','반가슴둘레 = 사이즈 호칭','Half chest = size',WSZ),
'seno':('Circonferenza seno','젖가슴둘레(바스트)','Bust circumference',[79,84,89,94,99,103,107,112,116,121,125,130,136]),
'alt_seno':('Altezza seno','유두 높이','Bust height',[24,25,25.5,26,26.5,27.5,28,28.5,29.5,30.5,31.5,32.5,33.5]),
'meta_dist_seno':('Metà distanza seno','유두 간격의 1/2','Half bust-point distance',[8,8.5,9,9.5,10,10.5,11,11.5,12,13,14,14.5,14.5]),
'vita_dav':('Lunghezza vita davanti','앞길이(앞 허리길이)','Front waist length',[40,42,43,45,46,46.5,47,47.5,48,48.5,49,49.5,50]),
'vita_die':('Lunghezza vita dietro','등길이(뒤 허리길이)','Back waist length',[38,40,41,43,44,44.5,45,45,45.5,46,46,46,47]),
'tot':('Lunghezza totale','총 길이','Total length',[95,98,101,105,107,109,110,112,114,115,116,117,118]),
'dorso':('Metà larghezza dorso','등너비의 1/2','Half back width',[16,17,18,19,19.5,20,20.5,20.5,21,21,21.5,22,22]),
'spalle':('Metà larghezza spalle','어깨너비의 1/2','Half shoulder width',[17.5,18.5,19.5,20.5,21,21.5,22,22,22.5,22.5,23,23.5,23.5]),
'vita':('Circonferenza vita','허리둘레','Waist circumference',[60,64,68,72,76,80,84,90,98,104,110,116,124]),
'fianchi':('Circonferenza fianchi','엉덩이둘레','Hip circumference',[88,92,96,100,104,108,112,116,120,124,128,134,140]),
'manica':('Lunghezza manica','소매길이(팔길이)','Sleeve (arm) length',[56,57,58,59,60,61,61,61,62,62,62,62,63]),
'gomito':('Lunghezza gomito','팔꿈치 길이','Elbow length',[30,30.5,31,31.5,32,32.5,33,33,33,33,33,33,34]),
'braccio':('Circonferenza braccio','위팔둘레','Upper-arm circumference',[28,30,32,34,36,38,40,42,44,46,48,50,52]),
'ascell':('Livello ascellare','겨드랑 깊이(진동 깊이)','Armpit level (scye depth)',[15.5,16.5,17.5,18.5,19.5,20.5,20.8,21,21.3,21.5,21.5,21.5,21.5]),
}
MSZ=[44,46,48,50,52,54]
M={
'altezza':('Altezza','키','Height',[172,174,176,179,181,183]),
'taglia':('Semi torace = taglia','반가슴둘레 = 사이즈 호칭','Half chest = size',MSZ),
'torace':('Circonferenza torace','가슴둘레','Chest circumference',[88,92,96,100,104,108]),
'vita':('Circonferenza vita','허리둘레','Waist circumference',[79,82,86,90,94,98]),
'fianchi':('Circonferenza fianchi','엉덩이둘레','Hip circumference',[91,94,98,102,106,110]),
'collo':('Circonferenza collo','목둘레','Neck circumference',[40,41,42,43,44,45]),
'spalle':('Metà larghezza spalle','어깨너비의 1/2','Half shoulder width',[21.5,22,22.5,23,23.5,24]),
'lvita':('Lunghezza vita','등길이(허리길이)','Waist length (back)',[46,47,48,49,50,50.7]),
'gomito':('Lunghezza gomito','팔꿈치 길이','Elbow length',[35,36,37,38,39,40]),
'manica':('Lunghezza manica','소매길이(팔길이)','Sleeve (arm) length',[63,64,65,66,67,68]),
'ginocchio':('Lunghezza ginocchio','무릎 길이','Knee length',[58,59,60,61,62,62.5]),
'pantalone':('Lunghezza pantalone','바지 길이','Trouser length',[104,106,108,110,112,114]),
'alt_fianchi':('Altezza fianchi','엉덩이 길이(허리~엉덩이)','Hip depth',[18.2,18.5,19,19.4,19.8,20.2]),
'cavallo':('Altezza cavallo','밑위 길이(샅 깊이)','Crotch depth',[24.5,25,25.5,26,26.5,27]),
'ascell':('Livello ascellare','겨드랑 깊이(진동 깊이)','Armpit level (scye depth)',[24,24.5,25,25.5,26,26.3]),
'braccio':('Circonferenza braccio','위팔둘레','Upper-arm circumference',[28,30,32,34,36,38]),
'polso':('Circonferenza polso','손목둘레','Wrist circumference',[20,21,22,23,23.7,24.5]),
}
# women ease grades (lo,hi) full values as printed
WG_COLS=['0°','1°','2°','3°','4°']
WG_DESC=[('capi a contatto con la pelle, intimo, costumi, bustini ecc.','피부에 닿는 옷, 속옷, 수영복, 뷔스티에 등','skin-tight garments, underwear, swimwear, bustiers'),
 ('abiti, camicette, gonne, pantaloni, ecc.','원피스, 블라우스, 스커트, 바지 등','dresses, blouses, skirts, trousers'),
 ('giacche, tailleur, scamiciati, ecc.','재킷, 테일러드 투피스(슈트), 점퍼스커트 등','jackets, tailored suits, pinafore dresses'),
 ('soprabiti, cappotti, impermeabili, ecc.','오버코트, 코트, 레인코트 등','overcoats, coats, raincoats'),
 ('capi con tessuti pesanti e/o imbottiti, pellicce, ecc.','두꺼운 원단 또는 패딩을 넣은 옷, 모피 등','heavy and/or padded garments, furs')]
WG={
'torace':('Circonferenza torace','가슴둘레','Chest circ.',[(-4,0),(2,6),(6,12),(12,16),(16,24)]),
'seno':('Circonferenza seno','젖가슴둘레','Bust circ.',[(-4,0),(2,6),(6,12),(12,16),(16,24)]),
'vita':('Circonferenza vita','허리둘레','Waist circ.',[(-4,0),(2,6),(6,12),(12,16),(16,24)]),
'fianchi':('Circonferenza fianchi','엉덩이둘레','Hip circ.',[(-4,0),(2,6),(6,12),(12,16),(16,24)]),
'spalle':('Larghezza spalle','어깨너비','Shoulder width',[(-4,0),(1,3),(1,3),(4,6),(4,6)]),
'dist_seni':('Distanza seni','유두 간격','Bust-point distance',[(-0.5,0),(0.25,0.75),(0.75,1.5),(1.5,2),(2,3)]),
'incavo':('Abbassamento incavo','진동 내림','Armhole lowering',[(-1,0),(0.25,1.5),(1.5,3),(3,4),(4,8)]),
'scollo':('Scollo','목둘레선(네크라인) 여유','Neckline',[(-0.25,0),(0.25,0.75),(0.75,1),(1,2),(2,3)]),
}
MG_COLS=[('Camicia e Gilet','셔츠·조끼','Shirt & waistcoat'),('Giacca modellata','몸에 맞춘(피티드) 재킷','Fitted jacket'),
 ('Giacca lenta e Cappotto modellato','여유 있는 재킷·피티드 코트','Loose jacket & fitted coat'),
 ('Cappotto e Giaccone','코트·두꺼운 재킷(하프코트)','Coat & heavy jacket'),('Impermeabile e Mantella','레인코트·망토','Raincoat & cape')]
MG={
'torace':('Circonferenza torace','가슴둘레','Chest circ.',[(10,14),(2,18),(16,22),(20,26),(24,30)]),
'vita':('Circonferenza vita','허리둘레','Waist circ.',[(10,16),(8,14),(2,18),(16,22),(20,24)]),
'fianchi':('Circonferenza fianchi','엉덩이둘레','Hip circ.',[(10,14),(10,16),(14,20),(18,24),(22,26)]),
'spalle':('Larghezza spalle','어깨너비','Shoulder width',[(1,1.5),(1.5,2),(2,2.5),(2.5,3.5),(3.5,4)]),
'lvita':('Lunghezza vita','등길이','Waist length',[None,(1,1.5),(1.5,2.5),(2,3),(2,3)]),
'incavo':('Abbassamento incavo','진동 내림','Armhole lowering',[(2,5),(1,3),(3,6),(3,6),(4,7)]),
'scollo':('Scollo','목둘레선 여유','Neckline',[None,(0.25,0.75),(1,2),(2,3),(2,3)]),
}
SUSPECT={('M','torace',1):'인쇄값 "da 2 a 18". 범위가 비정상적으로 넓고 이웃 칸(10~14, 16~22)과 맞지 않음 → "12 a 18"의 오타일 가능성',
         ('M','vita',2):'인쇄값 "da 2 a 18". 이웃 칸(8~14, 16~22)과 맞지 않음 → "12 a 18"의 오타일 가능성'}
def f(v): 
    if v is None: return '------------'
    s=('%g'%v).replace('.',','); return s
