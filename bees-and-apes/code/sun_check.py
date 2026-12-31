import math,datetime as D
def az(t,lat=46.154,lon=-0.689):
    # NOAA solar position
    jd=(t-D.datetime(2000,1,1,12)).total_seconds()/86400; T=jd/36525
    L=(280.46646+T*(36000.76983+.0003032*T))%360; M=math.radians(357.52911+T*(35999.05029-.0001537*T)); e=.016708634-T*.000042037
    C=math.sin(M)*(1.914602-T*.004817)+math.sin(2*M)*(.019993)+math.sin(3*M)*.000289
    om=math.radians(125.04-1934.136*T); lam=math.radians(L+C-.00569-.00478*math.sin(om)); eps=math.radians(23.439291-.0130042*T+.00256*math.cos(om))
    dec=math.asin(math.sin(eps)*math.sin(lam)); y=math.tan(eps/2)**2; l=math.radians(L)
    eq=4*math.degrees(y*math.sin(2*l)-2*e*math.sin(M)+4*e*y*math.sin(M)*math.cos(2*l)-.5*y*y*math.sin(4*l)-1.25*e*e*math.sin(2*M))
    tst=(t.hour*60+t.minute+t.second/60+eq+4*lon)%1440; H=math.radians(tst/4-180); p=math.radians(lat)
    return (math.degrees(math.atan2(math.sin(H),math.cos(H)*math.sin(p)-math.tan(dec)*math.cos(p)))+180)%360,eq
b=D.datetime(2022,6,21,10,49,15)
print('clock = French summer time (UTC+2):')
for p in range(5):
    a=[az(b+D.timedelta(minutes=2*p+m))[0] for m in (0,1,2)]; print(' piece',p,'start/mid/end',[round(x,1) for x in a],'used',[140.3,141.1,142.0,143.0,143.9][p])
for nm,h in (('if clock were UTC+1',1),('if clock were UTC',2)): print(nm,round(az(b+D.timedelta(hours=h))[0],1))
for m in (5,10,15,20,25,30,35): print('clock slow by',m,'min -> sun',round(az(b+D.timedelta(minutes=m))[0],1),'shift',round(az(b+D.timedelta(minutes=m))[0]-az(b)[0],1))
