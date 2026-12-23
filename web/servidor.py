"""Servidor local de la vista previa del showcase de Flowbyte.

Uso (desde la carpeta flowbyte-showcase):
    python web/servidor.py iniciar   [--puerto 8765]   arranca en segundo plano en http://localhost:PUERTO
    python web/servidor.py detener                     detiene el servidor arrancado con «iniciar»
    python web/servidor.py estado                      indica si está en marcha
    python web/servidor.py primer-plano [--puerto N]   arranca en esta terminal (Ctrl+C para parar)

Seguridad:
- Escucha solo en 127.0.0.1, no en la red local.
- Solo sirve una lista cerrada de rutas: la web (web/) y las imágenes públicas de assets/diagrams y
  assets/screenshots. Todo lo demás (incluida la carpeta _no_publicar/) responde 404.
- Solo la biblioteca estándar de Python. Sin dependencias ni servicios externos.
"""
import argparse
import http.server
import os
import signal
import socketserver
import subprocess
import sys
import time
import urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(RAIZ, "web")
PIDF = os.path.join(WEB, ".servidor.pid")
PUBLICO_WEB = {"/": "web/index.html", "/index.html": "web/index.html", "/estilos.css": "web/estilos.css",
               "/app.js": "web/app.js", "/favicon.svg": "web/favicon.svg"}
CARPETAS_IMG = {"/assets/diagrams/": (".svg", ".png"), "/assets/screenshots/": (".png",)}
TIPOS = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8",
         ".svg": "image/svg+xml", ".png": "image/png"}


def resolver(ruta):
    ruta = urllib.request.unquote(ruta.split("?", 1)[0].split("#", 1)[0])
    if ruta in PUBLICO_WEB:
        return os.path.join(RAIZ, PUBLICO_WEB[ruta])
    for pref, exts in CARPETAS_IMG.items():
        if ruta.startswith(pref):
            nombre = ruta[len(pref):]
            if "/" in nombre or "\\" in nombre or ".." in nombre or not nombre.endswith(exts):
                return None
            return os.path.join(RAIZ, pref.strip("/"), nombre)
    return None


class Manejador(http.server.BaseHTTPRequestHandler):
    server_version = "flowbyte-preview"
    sys_version = ""

    def do_GET(self, cuerpo=True):
        p = resolver(self.path)
        if not p or not os.path.isfile(p):
            self.send_error(404, "No encontrado")
            return
        datos = open(p, "rb").read()
        self.send_response(200)
        self.send_header("Content-Type", TIPOS.get(os.path.splitext(p)[1], "application/octet-stream"))
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; img-src 'self'; style-src 'self'; script-src 'self'; frame-ancestors 'none'")
        self.end_headers()
        if cuerpo:
            self.wfile.write(datos)

    def do_HEAD(self):
        self.do_GET(cuerpo=False)

    def log_message(self, fmt, *args):
        pass


def servir(puerto):
    socketserver.TCPServer.allow_reuse_address = True
    with http.server.ThreadingHTTPServer(("127.0.0.1", puerto), Manejador) as s:
        print(f"Vista previa en http://localhost:{puerto}  (Ctrl+C para parar)", flush=True)
        try:
            s.serve_forever()
        except KeyboardInterrupt:
            pass


def pid_vivo():
    if not os.path.exists(PIDF):
        return None
    try:
        pid, puerto = open(PIDF).read().split()
        pid, puerto = int(pid), int(puerto)
    except ValueError:
        return None
    try:
        urllib.request.urlopen(f"http://127.0.0.1:{puerto}/favicon.svg", timeout=2)
        return pid, puerto
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("orden", choices=["iniciar", "detener", "estado", "primer-plano"])
    ap.add_argument("--puerto", type=int, default=8765)
    a = ap.parse_args()
    if a.orden == "primer-plano":
        servir(a.puerto)
    elif a.orden == "iniciar":
        v = pid_vivo()
        if v:
            print(f"Ya está en marcha: http://localhost:{v[1]}  (pid {v[0]})")
            return
        flags = subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS if os.name == "nt" else 0
        proc = subprocess.Popen([sys.executable, "-I", os.path.abspath(__file__), "primer-plano", "--puerto", str(a.puerto)],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL,
                                creationflags=flags, start_new_session=(os.name != "nt"))
        open(PIDF, "w").write(f"{proc.pid} {a.puerto}")
        for _ in range(30):
            time.sleep(0.2)
            if pid_vivo():
                print(f"Iniciado: http://localhost:{a.puerto}  (pid {proc.pid})")
                return
        print("No se pudo iniciar (¿puerto ocupado?). Prueba con --puerto 8766.")
        sys.exit(1)
    elif a.orden == "detener":
        v = pid_vivo()
        if not v:
            print("No está en marcha.")
            if os.path.exists(PIDF):
                os.remove(PIDF)
            return
        if os.name == "nt":
            subprocess.run(["taskkill", "/PID", str(v[0]), "/F"], capture_output=True)
        else:
            os.kill(v[0], signal.SIGTERM)
        os.remove(PIDF)
        print("Detenido.")
    else:
        v = pid_vivo()
        print(f"En marcha: http://localhost:{v[1]}  (pid {v[0]})" if v else "Detenido.")


if __name__ == "__main__":
    main()
