import importlib.util
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('overlay', Path(__file__).with_name('superponer_logo.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class Protecciones(unittest.TestCase):
    def test_tiempo_corto(self):
        self.assertLess(m.segundo_valido({'duracion_s':2, 'fps':25}, 10), 2)
    def test_audio_vacio(self):
        self.assertEqual(m.huellas_audio(Path('sin-audio'), 0), [])
    def test_rechaza_hdr_y_10bits(self):
        self.assertFalse(m.formato_seguro({'video_stream': {'pix_fmt':'yuv420p10le','color_transfer':'smpte2084'}}))
        self.assertFalse(m.formato_seguro({'video_stream': {'pix_fmt':'yuv420p','color_primaries':'bt2020'}}))
        self.assertTrue(m.formato_seguro({'video_stream': {'pix_fmt':'yuv420p','color_primaries':'bt709'}}))
    def test_rotacion(self):
        info='''{"streams":[{"codec_type":"video","width":1920,"height":1080,"avg_frame_rate":"25/1","side_data_list":[{"rotation":90}]}],"format":{"duration":"1"}}'''
        with patch.object(m, 'run', return_value=SimpleNamespace(returncode=0, stdout=info)):
            result=m.sonda(Path('example'))
        self.assertEqual((result['ancho'],result['alto']), (1080,1920))
    def test_limite_no_eludible(self):
        with tempfile.TemporaryDirectory() as d:
            a=SimpleNamespace(video='input', salida=str(Path(d)/'out.mp4'), logo='logo', margen=7, forzar=True, segundos=0, crf=15)
            with patch.object(m,'leer_circulo',return_value=((1,1),1)), patch.object(m,'geometria',return_value={'x':-1,'y':0,'ancho':10,'alto':10,'diametro':10}), patch.object(m,'sonda',return_value={'ancho':100,'alto':100}):
                self.assertEqual(m.cmd_aplicar(a),1)
    def test_fallo_preserva_destino(self):
        with tempfile.TemporaryDirectory() as d:
            out=Path(d)/'out.mp4'; out.write_bytes(b'bueno')
            a=SimpleNamespace(video='input',salida=str(out),logo='logo',margen=7,forzar=True,segundos=0,crf=15)
            geo={'x':1,'y':50,'ancho':10,'alto':10,'diametro':10}
            info={'ancho':100,'alto':100,'video_stream':{'pix_fmt':'yuv420p'}}
            with patch.object(m,'leer_circulo',return_value=((1,1),1)),patch.object(m,'geometria',return_value=geo),patch.object(m,'sonda',return_value=info),patch.object(m.subprocess,'run',return_value=SimpleNamespace(returncode=1)):
                self.assertEqual(m.cmd_aplicar(a),1)
            self.assertEqual(out.read_bytes(),b'bueno')
            self.assertEqual([p.name for p in Path(d).iterdir()],['out.mp4'])
    def test_verificacion_muestra_no_es_cobertura_total(self):
        info={'ancho':100,'alto':100,'duracion_s':1,'duracion':'1','fps':25,'audio_count':0}
        a=SimpleNamespace(original='a',resultado='b',zona='',segundo=0)
        with patch.object(m,'sonda',return_value=info):
            self.assertEqual(m.cmd_verificar(a),1)

if __name__=='__main__': unittest.main()
