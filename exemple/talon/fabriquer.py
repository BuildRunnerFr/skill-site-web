# Écrit index.html : évite de recopier douze tickets à la main.
piles=[("Matériel","305,80",0,[("Négoce Aubrac","04/11","186,00",8,4,-14),("Point Vis","12/11","47,80",54,30,9),("Loca Chantier","19/11","72,00",30,58,-7)]),
("Carburant","204,40",1,[("Station des Halles","02/11","68,40",70,2,12),("Relais du Pont","10/11","74,10",2,46,17),("Station des Halles","23/11","61,90",44,8,-19)]),
("Repas","41,30",2,[("Chez Mado","05/11","15,50",24,22,6),("Boulangerie Petit","13/11","8,90",76,52,-11),("Le Routier","24/11","16,90",12,68,-4)]),
("Route","33,80",3,[("Péage A7","03/11","12,40",60,64,15),("Parking Gare","17/11","9,00",34,36,-24),("Péage A7","26/11","12,40",74,26,-8)])]
P=""; n=0
for nom,tot,c,ts in piles:
    P+=f'<section class="pile" style="--c:{c}"><h3 class="m">{nom}</h3><ul>'
    for f,d,m,x,y,r in ts:
        k=(n*7)%12; n+=1
        P+=f'<li class="petit m" style="--x:{x};--y:{y};--r:{r}deg;--i:{k}"><span>{f}</span> <b>{m}&nbsp;€</b><small>{d}</small></li>'
    P+=f'</ul><p class="total m">{tot}&nbsp;€</p></section>'
t=open('modele.html').read().replace('<!--PILES-->',P); open('index.html','w').write(t)
