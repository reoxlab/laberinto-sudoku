"""Validación independiente de rutas, conteos y máster codificado."""
import json
from pathlib import Path
from subprocess import check_output
import numpy as np
from calculo import comparar, sudoku, PUZZLE
from laberinto.core import vecinos_abiertos, generar_laberinto
from render import VIDEO, cuadro


def test_laberinto():
    """Sin argumentos ni retorno, comprueba semilla, medidas y continuidad sin cruzar muros."""
    mapa, datos = comparar()
    assert mapa.shape == (21,25)
    assert np.array_equal(mapa,generar_laberinto(12229))
    assert [(r['pisadas'],r['longitud']) for r in datos] == [(353,166),(325,110),(510,70),(454,70)]
    for r in datos:
        ruta = r['camino']
        assert ruta[0]==(0,0) and ruta[-1]==(20,24)
        assert len(ruta)==len(set(ruta))==r['longitud']+1
        assert all(b in vecinos_abiertos(mapa,*a) for a,b in zip(ruta,ruta[1:]))
    eventos = datos[0]['eventos']
    assert len(set(c for c,_ in eventos)) == sum(ida for _,ida in eventos) == 353
    assert all(b in vecinos_abiertos(mapa,*a) for (a,_),(b,_) in zip(eventos,eventos[1:]))


def test_sudoku():
    """Sin argumentos ni retorno, verifica pistas, restricciones y borrados de la traza."""
    sol,n,cambios = sudoku()
    tabla = list(map(int,''.join(PUZZLE)))
    assert tabla.count(0)==51 and n==37652
    assert sum(n==0 for _,n in cambios)==4157
    assert all(not v or sol[i]==v for i,v in enumerate(tabla))
    for i,v in cambios:
        assert bool(tabla[i]) != bool(v)
        tabla[i] = v
    assert tabla==sol
    a = np.array(sol).reshape(9,9)
    for grupos in (a,a.T,a.reshape(3,3,3,3).transpose(0,2,1,3).reshape(9,9)):
        assert all(set(g)==set(range(1,10)) for g in grupos)


def test_muestra_base():
    """Sin argumentos ni retorno, compara las victorias estrictas con los datos del lote iterativo."""
    a = np.loadtxt('medidas/base.csv',skiprows=1,delimiter=',')[:,::2]
    assert len(a)==20000
    assert sum((a[:,0]>0)&(a[:,0]<a[:,1:].min(axis=1)))==12996


def test_formato():
    """Sin argumentos ni retorno, comprueba ambas pistas del MP4 mediante ffprobe."""
    v,a = json.loads(check_output(['ffprobe','-v','error','-show_streams','-of','json',VIDEO]))['streams']
    assert (v['codec_name'],v['width'],v['height'],v['avg_frame_rate'],v['nb_frames'])==('h264',1080,1920,'30/1','1350')
    assert a['codec_name']=='aac' and float(a['duration'])==float(v['duration'])==45


def test_planos():
    """Sin argumentos ni retorno, verifica movimiento inicial y tarjeta en cada cuadro decodificado."""
    datos = check_output(['ffmpeg','-v','error','-i',VIDEO,'-vf','scale=108:192','-pix_fmt','rgb24','-f','rawvideo','-'])
    frames = np.frombuffer(datos,np.uint8).reshape(1350,192,108,3)
    assert np.abs(frames[0,49:58,4:14].astype(int)-frames[1,49:58,4:14]).max()>40
    assert np.array_equal(frames[:,175,50,0]>100,np.arange(1350)>=1260)
    for i in [0,180,660,900,1170,1305]:
        referencia = np.asarray(cuadro(i).resize((108,192)),dtype=float)
        assert abs(referencia-frames[i]).mean()<7
    assert 'inspirado en' not in Path('render.py').read_text().lower()
