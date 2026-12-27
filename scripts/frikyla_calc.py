"""Frikyla estimate: fan coil (Aermec FCW422/522/322 data) on the borehole through a plate exchanger.

Prints dew points, fan coil output against water temperature, output with the
exchanger in between, propane saturation pressures (bar(g)) and pipe pressure drop.
Needs CoolProp. Results are used in docs/frikyla.md. An estimate, not measured.
"""
import math
import CoolProp.CoolProp as C
# Aermec FCW42x: 27/19, 7/12, total 3.45 sens 2.5 @ medium, 593 l/h, 470 m3/h
def dew(T,rh):return C.HAPropsSI('D','T',T+273.15,'P',101325,'R',rh)-273.15
print('dew 26/50',dew(26,.5),'26/60',dew(26,.6),'25/50',dew(25,.5),'22/60 basement',dew(22,.6))
# simple NTU model: enthalpy effectiveness from rated point against saturated air at water inlet
def rated(tot,sens,air):
    ma=air*1.19/3600
    hi=C.HAPropsSI('H','T',300.15,'P',101325,'B',292.15)/1e3
    hs=C.HAPropsSI('H','T',280.15,'P',101325,'R',1)/1e3
    return ma,tot/(ma*(hi-hs)),sens/(ma*1.02*(27-7))
for n,(t,s,a) in {'422 L':(3.0,2.01,370),'422 M':(3.45,2.5,470),'422 H':(3.8,2.85,540),'522 L':(4,2.85,535),'522 M':(6,4.5,859),'322 H':(2.4,1.97,440)}.items():
    ma,eh,es=rated(t,s,a)
    row=[]
    for Tw in(9,11,13,15):
        T,R=26,.5
        hi=C.HAPropsSI('H','T',T+273.15,'P',101325,'R',R)/1e3; hs=C.HAPropsSI('H','T',Tw+273.15,'P',101325,'R',1)/1e3
        qs=es*ma*1.02*(T-Tw); qt=max(qs,eh*ma*(hi-hs)); row.append((Tw,round(qs,2),round(qt,2)))
    print(n,'epsH %.2f epsS %.2f'%(eh,es),row)
# HX: 3 kW, brine 1.2 m3/h & water 0.6 m3/h, UA
for UA in (0.6,1.0,1.5,2.0):
  Cb=1.0*960/3600*4.2; Cw=.6*1030/3600*3.8
  Cmin,Cmax=min(Cb,Cw),max(Cb,Cw);r=Cmin/Cmax;N=UA/Cmin
  e=(1-math.exp(-N*(1-r)))/(1-r*math.exp(-N*(1-r)))
  print('UA',UA,'eps',round(e,2))
  for Tb in(6,8,10,12):
    # total coil 422M: water in Tw -> q
    ma,eh,es=rated(3.45,2.5,470)
    hi=C.HAPropsSI('H','T',299.15,'P',101325,'R',.5)/1e3
    lo,hi2=Tb,26
    for _ in range(50):
      Tw=(lo+hi2)/2
      hs=C.HAPropsSI('H','T',Tw+273.15,'P',101325,'R',1)/1e3
      q=max(es*ma*1.02*(26-Tw),eh*ma*(hi-hs)); Tr=Tw+q/Cw
      if e*Cmin*(Tr-Tb)>q: hi2=Tw
      else: lo=Tw
    print('  brine',Tb,'water in',round(Tw,1),'ret',round(Tr,1),'q',round(q,2),'sens',round(es*ma*1.02*(26-Tw),2),'brine out',round(Tb+q/Cb,1))
for T in (2,5,8,10,15,22,25): print('R290 sat',T,round(C.PropsSI('P','T',T+273.15,'Q',1,'Propane')/1e5-1.013,2))
# hydraulics: 0.6 m3/h of 30% PG at 12C in 22x1 Cu (ID20), 2x8 m
rho,mu=1030,3.2e-3
for ID in(.016,.020,.0204):
  v=.6/3600/(math.pi/4*ID**2);Re=rho*v*ID/mu;f=64/Re if Re<2300 else .316/Re**.25
  print(ID,round(v,2),round(Re),'Pa/m',round(f/ID*rho*v*v/2))
