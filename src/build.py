import base64,seo
def b64(f): return 'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
for src,out in [('template.html','index.html'),('template_hu.html','hu.html')]:
  try: t=open(src).read()
  except FileNotFoundError: continue
  for k,f in [('REKA','img/reka.webp'),('DOG1','img/dog1.webp'),('DV1','img/dv1.webp'),('DV2','img/dv2.webp'),('DIB','img/dib.webp'),('MYF','img/myf.webp'),('HAG','img/hag.webp'),('ALB1','img/alb1.webp'),('ALB2','img/alb2.webp'),('ALG','img/alg.webp'),('AL1','img/al1.webp'),('AL2','img/al2.webp'),('AL3','img/al3.webp'),('TM1','img/tm1.webp'),('TM2','img/tm2.webp'),('TM3','img/tm3.webp'),('TM4','img/tm4.webp'),('RT1','img/rt1.webp'),('RT2','img/rt2.webp'),('HVG1','img/hvg1.webp'),('HVG2','img/hvg2.webp'),('HEAD','img/head.webp'),('CHESS','img/chess.webp'),('HORSE','img/horse2.webp'),('HEADL','img/head_l.webp'),('BENJI','img/benji.webp'),('LUCIFER','img/lucifer.webp'),('LRBG','img/lrbg.webp'),('RTBG','img/rtbg.webp'),('FD1','img/fd1.webp'),('FD2','img/fd2.webp'),('FD3','img/fd3.webp'),('FD4','img/fd4.webp'),('FD5','img/fd5.webp'),('UTAZ','img/utazas.webp'),('CTCG','img/ctcg.webp'),('LAN1','img/lan1.webp'),('LAN2','img/lan2.webp'),('HORSE2','img/horse2.webp'),('OHR','img/ohr.webp'),('KRM','img/krm.webp'),('NY1','img/ny1.webp'),('NY2','img/ny2.webp'),('NY3','img/ny3.webp')]+[('TR%d'%i,'img/tr%d.webp'%i) for i in range(10)]: t=t.replace('{{'+k+'}}',b64(f))
  t=t.replace('{{YEARS}}','6')
  for k in ['dibook','ctc','localhero','mineshow','corvinus','improwww','weborigo','routon','legend','wenna','mmp','zyntern','albania','myf','telemeteor','ctc2','playit','snow','comiccon']: t=t.replace('{{L_'+k+'}}',b64('logos/'+k+'.webp'))
  t=seo.main_page(t,out)
  open('/mnt/project-files/contentpoet/'+out,'w').write(t)
