"""Se ejecuta desde la raíz del repositorio con python3 render.py."""
from functools import lru_cache
from pathlib import Path
from subprocess import Popen, PIPE, run
from textwrap import dedent
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from calculo import comparar, sudoku, PUZZLE
from musica import sintetizar

ORO, VINO, BLANCO = '#CCA757', '#80001E', '#FFF9EC'
GRIS, ROSA, LUZ = '#BCB8BC', '#FF7186', '#FFDB86'
VIDEO = 'video/laberinto-sudoku-9x16-v100.mp4'
MAPA, RESULTADOS = comparar()
SOL, INTENTOS, CAMBIOS = sudoku()
BORRADOS = sum(n == 0 for _, n in CAMBIOS)
LOGO = Image.open('assets/logo-v2.png').convert('RGB')
CX = 495


@lru_cache(None)
def fuente(tam, peso):
    """Devuelve Montserrat para tamaño en píxeles y peso, o monoespaciada si el peso es cero."""
    if not peso:
        return ImageFont.truetype('DejaVuSansMono.ttf', tam)
    f = ImageFont.truetype('assets/Montserrat-Variable.ttf', tam)
    f.set_variation_by_axes([peso])
    return f


def texto(im, y, s, tam, color=BLANCO, peso=700, x=CX, ancho=915, ancla='mm'):
    """Dibuja s en im sin devolver valor. Posición, tamaño y ancho en píxeles.
    El peso y el ancla fijan la fuente y su alineación. Reduce si rebasa el margen.
    """
    f = fuente(tam, peso)
    while f.getlength(s) > ancho:
        tam -= 1
        f = fuente(tam, peso)
    ImageDraw.Draw(im).text((x,y), s, font=f, anchor=ancla, fill=color)


def fondo():
    """Sin argumentos, devuelve el fondo de carbón con luz vino y cabecera fija."""
    y,x = np.ogrid[:1920,:1080]
    luz = np.exp(-((y-510)/660)**2-((x-140)/750)**2)
    im = Image.fromarray((np.array([19,19,21])+luz[:,:,None]*[37,0,9]).astype('uint8'))
    d = ImageDraw.Draw(im)
    im.paste(LOGO.resize((108,108)), (43,22))
    texto(im,76,'REOX LAB',47,ORO,800,165,400,'lm')
    texto(im,78,'PIENSA RECURSIVO',28,GRIS,650,780)
    d.rounded_rectangle((55,137,468,199),31,fill=VINO)
    texto(im,167,'Simulado con Python',31,BLANCO,650,261)
    d.line((493,168,947,168),ORO,2)
    return im


BASE = fondo()
PAREDES = Image.new('RGB',(904,760),'#19191E')
for (f,c), bits in np.ndenumerate(MAPA):
    x,y = 2+c*36,2+f*36
    if not bits & 1:
        ImageDraw.Draw(PAREDES).line((x,y,x+36,y),'#B4ACAA',4)
    if not bits & 8:
        ImageDraw.Draw(PAREDES).line((x,y,x,y+36),'#B4ACAA',4)
ImageDraw.Draw(PAREDES).rectangle((0,0,903,759),outline=ORO,width=4)
TRAZAS = []
ruta, descartadas = [], []
for celda, ida in RESULTADOS[0]['eventos']:
    if ida:
        ruta.append(celda)
    else:
        descartadas.append(ruta.pop())
    TRAZAS.append((ruta.copy(),descartadas.copy(),ida))


def centro(celda):
    """Convierte el par fila y columna en coordenadas locales del centro en píxeles."""
    f,c = celda
    return (20+c*36,20+f*36)


def laberinto(im, ruta, descartes, pos=None, vuelta=False):
    """Pinta en im el trayecto y los descartes. Posición opcional en píxeles y
    vuelta booleana para el color del punto. No devuelve valor.
    """
    tablero = PAREDES.copy()
    d = ImageDraw.Draw(tablero)
    for celda in descartes:
        d.circle(centro(celda),8,'#A13A51')
    puntos = list(map(centro,ruta))
    d.line(puntos,LUZ,10,joint='curve')
    d.circle(puntos[0],10,ORO)
    d.circle(centro((20,24)),14,VINO,BLANCO,4)
    p = pos if pos is not None else puntos[-1]
    d.circle(p,17,ROSA if vuelta else ORO)
    d.circle(p,10,BLANCO)
    im.paste(tablero,(43,490))


@lru_cache(None)
def digito(n, color):
    """Devuelve una ficha de Sudoku para el entero n y su color, con cero vacío."""
    ficha = Image.new('RGB',(100,100),'#212126' if color==BLANCO else '#19191E')
    if n:
        texto(ficha,47,str(n),61,color,650,50)
    return ficha


def rejilla(im, indice):
    """Dibuja sin retorno el Sudoku en im tras indice cambios. Si es negativo muestra la solución."""
    tabla = [int(n) for fila in PUZZLE for n in fila]
    datos = tabla.copy()
    if indice < 0:
        tabla = SOL
    else:
        for i,n in CAMBIOS[:indice]:
            tabla[i] = n
    d = ImageDraw.Draw(im)
    for j,n in enumerate(tabla):
        x,y = 45+100*(j%9),420+100*(j//9)
        im.paste(digito(n, BLANCO if datos[j] else LUZ),(x,y))
        if indice>0 and j == CAMBIOS[indice-1][0]:
            d.rounded_rectangle((x+6,y+6,x+94,y+94),14,outline=ORO if n else ROSA,width=6)
    for j in range(10):
        p = 100*j
        color,w = ('#67636A',2) if j%3 else (ORO,6)
        d.line((45+p,420,45+p,1320),color,w)
        d.line((45,420+p,945,420+p),color,w)


def cifra(im, valor, unidad):
    """Escribe en im un entero y su unidad en una línea, sin retorno y con millares separados."""
    texto(im,1455,f'{valor:,} {unidad}'.replace(',','.'),78,LUZ,750)


def cuadro(i):
    """Recibe el índice a 30 fps y devuelve el fotograma RGB. El avance se interpola por tramos."""
    t = i/30
    im = BASE.copy()
    if t>=42:
        im.paste(VINO,(0,0,1080,1920))
        mascara = Image.new('L',(340,340))
        ImageDraw.Draw(mascara).ellipse((0,0,339,339),fill=255)
        im.paste(LOGO.resize((340,340)),(370,435),mascara)
        texto(im,878,'¡Suscríbete!',116,ORO,800,540,880)
        texto(im,1030,'Ciencia y tecnología sin humo',51,BLANCO,600,540,860)
        texto(im,1190,'@reoxlab',69,ORO,750,540)
    elif t<10:
        texto(im,305,'¿Probar y retroceder hasta salir?' if t<3 else 'Búsqueda en profundidad',62)
        a = np.interp(t,[0,3,5,6.6,9.6,10],[.3,45,138,150,len(TRAZAS)-1,len(TRAZAS)-1])
        j = int(a)
        camino,fuera,ida = TRAZAS[j]
        p = np.array(centro(camino[-1]))
        q = np.array(centro(TRAZAS[min(j+1,len(TRAZAS)-1)][0][-1]))
        laberinto(im,camino,fuera,tuple(p+(q-p)*(a-j)),not ida)
        texto(im,416,'ENTRADA',28,ORO,700,132)
        texto(im,1300,'SALIDA',28,ORO,700,876)
        retro = 5<=t<6.6
        texto(im,1420,'Se desanda el camino' if retro else 'Se prueba una ruta',57,ROSA if retro else LUZ)
        texto(im,1515,'El rojo marca las ramas descartadas.',40,GRIS,500)
    elif t<24:
        texto(im,305,'Sudoku' if t<20 else 'La llamada recursiva',70)
        k = int(np.interp(t,[10,14,18,20,24],[0,10,1100,5100,len(CAMBIOS)]))
        rejilla(im,k)
        if t<20:
            texto(im,1430,'Se prueba un dígito' if t<12 else 'Si falla, se borra',60,LUZ)
            texto(im,1520,'Sin repetir en fila, columna ni bloque.',39,GRIS,500)
        else:
            codigo = Path('calculo.py').read_text().split('            tabla[i] = n\n')
            codigo = '            tabla[i] = n\n'+codigo[1].split('            cambios.append((i, 0))')[0]
            d = ImageDraw.Draw(im)
            d.rounded_rectangle((32,645,962,1080),30,fill='#131315',outline=ORO,width=4)
            for j,linea in enumerate(dedent(codigo).splitlines()):
                texto(im,715+j*73,linea,46,[BLANCO,GRIS,LUZ,LUZ,ROSA][j],0,74,850,'lm')
            texto(im,1440,'Si la llamada falla,',56)
            texto(im,1520,'se vuelve a dejar la celda vacía.',44,LUZ,600)
    elif t<36:
        j = int((t-24)//3)
        texto(im,282,'¿Qué camino se obtiene?',63)
        for l,(s,x) in enumerate(zip(['DFS recursivo','Mano','BFS','A*'],[230,523,728,885])):
            texto(im,397,s,40,LUZ if j==l else GRIS,750 if j==l else 500,x)
            if j==l:
                ImageDraw.Draw(im).line((x-57,440,x+57,440),ORO,6)
        r = RESULTADOS[j]
        laberinto(im,r['camino'],set(r.get('orden',r.get('recorrido',TRAZAS[-1][1])))-set(r['camino']))
        texto(im,1342,['Profundidad con retroceso','Mano derecha en la pared','Búsqueda en anchura','Búsqueda con heurística'][j],46)
        if t%3<1.5:
            cifra(im,r['pisadas'],'pisadas')
        else:
            cifra(im,r['longitud'],'pasos en la ruta')
    else:
        texto(im,280,'Sí, en ambos casos.',69)
        j = int((t-36)//1.5)
        if j<2:
            texto(im,397,'Laberinto · DFS recursivo',45,ORO)
            laberinto(im,*TRAZAS[-1][:2])
        else:
            rejilla(im,-1)
        cifra(im,[RESULTADOS[0]['pisadas'],RESULTADOS[0]['longitud'],INTENTOS,BORRADOS][j],
              ['pisadas','pasos en la ruta','intentos','retrocesos'][j])
        texto(im,1550,'Se prueba y se retrocede.',42,GRIS,600)
    return im


if __name__ == '__main__':
    sintetizar()
    with Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
                '-s','1080x1920','-r','30','-i','-','-i','/tmp/laberinto.wav','-c:v',
                'libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',
                '-c:a','aac','-b:a','192k','-movflags','+faststart',VIDEO],stdin=PIPE) as proc:
        for i in range(1350):
            proc.stdin.write(cuadro(i).tobytes())
    if proc.returncode:
        raise RuntimeError(proc.returncode)
    run(['ffmpeg','-loglevel','error','-y','-ss','30','-i',VIDEO,'-frames:v','1',
         'video/laberinto-sudoku-portada.png'],check=True)
