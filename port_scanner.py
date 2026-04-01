#!/usr/bin/env python3
"""
port_scanner.py - Escáner de puertos educativo
Uso ético: solo escanear IPs/hosts que te pertenecen o tenés permiso explícito.
"""

import socket
import argparse
import concurrent.futures
import sys
from datetime import datetime

# Puertos comunes y sus servicios
COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
    443: "HTTPS", 445: "SMB", 3306: "MySQL", 3389: "RDP",
    5432: "PostgreSQL", 6379: "Redis", 8080: "HTTP-Alt", 8443: "HTTPS-Alt",
    27017: "MongoDB", 5900: "VNC", 11211: "Memcached", 9200: "Elasticsearch"
}


def resolver_host(host: str) -> str:
    """Resuelve un hostname a IP. Retorna la misma IP si ya es una."""
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        print(f"[ERROR] No se pudo resolver el host: {host}")
        sys.exit(1)


def escanear_puerto(ip: str, puerto: int, timeout: float) -> dict | None:
    """
    Intenta conectarse a un puerto. 
    Retorna un dict con info si está abierto, None si está cerrado.
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            resultado = s.connect_ex((ip, puerto))
            if resultado == 0:
                servicio = COMMON_PORTS.get(puerto, "desconocido")
                # Intentar obtener el banner del servicio
                banner = ""
                try:
                    s.send(b"HEAD / HTTP/1.0\r\n\r\n")
                    banner = s.recv(1024).decode("utf-8", errors="ignore").strip()[:80]
                except Exception:
                    pass
                return {"puerto": puerto, "servicio": servicio, "banner": banner}
    except socket.error:
        pass
    return None


def escanear_rango(ip: str, inicio: int, fin: int, timeout: float, hilos: int, verbose: bool) -> list:
    """Escanea un rango de puertos usando threading para mayor velocidad."""
    puertos_abiertos = []
    total = fin - inicio + 1

    print(f"\n[*] Escaneando {ip} — puertos {inicio} al {fin} ({total} puertos)")
    print(f"[*] Timeout: {timeout}s | Hilos: {hilos}\n")

    with concurrent.futures.ThreadPoolExecutor(max_workers=hilos) as executor:
        futuros = {
            executor.submit(escanear_puerto, ip, p, timeout): p
            for p in range(inicio, fin + 1)
        }
        completados = 0
        for futuro in concurrent.futures.as_completed(futuros):
            completados += 1
            resultado = futuro.result()
            if resultado:
                puertos_abiertos.append(resultado)
                print(f"  [ABIERTO] Puerto {resultado['puerto']:5d}/tcp  →  {resultado['servicio']}")
                if verbose and resultado["banner"]:
                    print(f"           Banner: {resultado['banner']}")

    return sorted(puertos_abiertos, key=lambda x: x["puerto"])


def mostrar_resumen(ip: str, host_original: str, puertos_abiertos: list, inicio_tiempo: datetime):
    """Muestra un resumen final del escaneo."""
    duracion = (datetime.now() - inicio_tiempo).total_seconds()
    print("\n" + "=" * 55)
    print(f"  RESUMEN DEL ESCANEO")
    print("=" * 55)
    print(f"  Host        : {host_original} ({ip})")
    print(f"  Puertos     : {len(puertos_abiertos)} abiertos encontrados")
    print(f"  Duración    : {duracion:.2f} segundos")
    print("=" * 55)

    if puertos_abiertos:
        print(f"\n  {'PUERTO':<10} {'SERVICIO':<20} {'BANNER'}")
        print("  " + "-" * 50)
        for p in puertos_abiertos:
            banner = p['banner'][:30] + "..." if len(p['banner']) > 30 else p['banner']
            print(f"  {p['puerto']:<10} {p['servicio']:<20} {banner}")
    else:
        print("\n  No se encontraron puertos abiertos.")

    print()


def main():
    parser = argparse.ArgumentParser(
        description="🔍 Escáner de puertos educativo — solo usar en hosts propios o con permiso.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python port_scanner.py 192.168.1.1
  python port_scanner.py 192.168.1.1 --inicio 1 --fin 1024
  python port_scanner.py mi-servidor.com --comunes
  python port_scanner.py 10.0.0.1 --timeout 0.5 --hilos 200 --verbose
        """
    )

    parser.add_argument("host", help="IP o hostname a escanear")
    parser.add_argument("--inicio", type=int, default=1, help="Puerto inicial (default: 1)")
    parser.add_argument("--fin", type=int, default=1024, help="Puerto final (default: 1024)")
    parser.add_argument("--comunes", action="store_true", help="Escanear solo los puertos más comunes")
    parser.add_argument("--timeout", type=float, default=1.0, help="Timeout por puerto en segundos (default: 1.0)")
    parser.add_argument("--hilos", type=int, default=100, help="Cantidad de hilos paralelos (default: 100)")
    parser.add_argument("--verbose", action="store_true", help="Mostrar banner de servicios si está disponible")

    args = parser.parse_args()

    # Validaciones
    if args.inicio < 1 or args.fin > 65535 or args.inicio > args.fin:
        print("[ERROR] Rango de puertos inválido. Debe estar entre 1 y 65535.")
        sys.exit(1)

    if args.hilos < 1 or args.hilos > 500:
        print("[ERROR] La cantidad de hilos debe estar entre 1 y 500.")
        sys.exit(1)

    print("=" * 55)
    print("  PORT SCANNER — Uso educativo y ético")
    print("=" * 55)
    print("  ⚠️  Solo escanear hosts propios o con permiso.")
    print("=" * 55)

    ip = resolver_host(args.host)
    inicio_tiempo = datetime.now()
    print(f"\n[*] Inicio: {inicio_tiempo.strftime('%Y-%m-%d %H:%M:%S')}")

    if args.comunes:
        # Escanear solo la lista de puertos conocidos
        print(f"\n[*] Escaneando {ip} — {len(COMMON_PORTS)} puertos comunes\n")
        puertos_abiertos = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.hilos) as executor:
            futuros = {
                executor.submit(escanear_puerto, ip, p, args.timeout): p
                for p in COMMON_PORTS
            }
            for futuro in concurrent.futures.as_completed(futuros):
                resultado = futuro.result()
                if resultado:
                    puertos_abiertos.append(resultado)
                    print(f"  [ABIERTO] Puerto {resultado['puerto']:5d}/tcp  →  {resultado['servicio']}")
                    if args.verbose and resultado["banner"]:
                        print(f"           Banner: {resultado['banner']}")
        puertos_abiertos = sorted(puertos_abiertos, key=lambda x: x["puerto"])
    else:
        puertos_abiertos = escanear_rango(ip, args.inicio, args.fin, args.timeout, args.hilos, args.verbose)

    mostrar_resumen(ip, args.host, puertos_abiertos, inicio_tiempo)


if __name__ == "__main__":
    main()
