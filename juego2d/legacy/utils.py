import os
import cv2
import logging

logger = logging.getLogger(__name__)

_BASE = os.path.dirname(__file__)

def _res(path: str) -> str:
    if os.path.isabs(path):
        return path
    p1 = os.path.join(_BASE, path)
    if os.path.exists(p1):
        return p1
    p2 = os.path.join(os.getcwd(), path)
    return p2


def load_image(path: str, size: tuple = None):
    """Carga una imagen desde la ruta dada usando OpenCV.""" 
    posibles = []
    if os.path.isabs(path):
        posibles.append(path)
    else:
        posibles.append(os.path.join(_BASE, path))
        posibles.append(os.path.join(os.getcwd(), path))

    img = None
    for p in posibles:
        try:
            img = cv2.imread(p)
            if img is not None:
                logger.debug('load_image: cargada %s', p)
                break
        except Exception as e:
            logger.debug('load_image: error leyendo %s: %s', p, e)
            img = None

    if img is not None and size:
        try:
            img = cv2.resize(img, (int(size[0]), int(size[1])))
        except Exception as e:
            logger.debug('load_image: resize falló para %s: %s', p, e)
            return None
    return img
