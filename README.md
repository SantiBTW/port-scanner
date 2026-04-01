# 🔍 Port Scanner

Escáner de puertos en Python, desarrollado con fines **educativos y éticos**.

## ⚠️ Aviso Legal

> Este script debe usarse **únicamente** en sistemas propios o en los que tenés autorización explícita del propietario. Escanear puertos sin permiso puede ser ilegal en tu país. El autor no se responsabiliza por el uso indebido de esta herramienta.

---

## 📋 Descripción

Herramienta de línea de comandos que escanea puertos TCP en una IP o hostname para detectar cuáles están abiertos y qué servicios corren en ellos. Útil para:

- Auditar tu propia red o servidor
- Aprender cómo funcionan las conexiones TCP/IP
- Entender qué servicios tiene expuestos un sistema

## 🛠️ Tecnologías

- Python 3.10+
- `socket` — conexiones TCP
- `argparse` — interfaz de línea de comandos
- `concurrent.futures` — escaneo paralelo con threads

## 🚀 Instalación

No requiere librerías externas. Solo necesitás Python 3.

```bash
git clone https://github.com/tu-usuario/port-scanner.git
cd port-scanner
```

## 💻 Uso

```bash
# Escaneo básico (puertos 1-1024)
python port_scanner.py 192.168.1.1

# Escaneo de rango personalizado
python port_scanner.py 192.168.1.1 --inicio 1 --fin 65535

# Solo puertos comunes conocidos (más rápido)
python port_scanner.py mi-servidor.com --comunes

# Con más detalle (banner de servicios)
python port_scanner.py 10.0.0.1 --verbose

# Ajustar velocidad (más hilos = más rápido, más ruidoso)
python port_scanner.py 192.168.1.1 --hilos 200 --timeout 0.5
```

## ⚙️ Opciones

| Argumento | Descripción | Default |
|-----------|-------------|---------|
| `host` | IP o hostname objetivo | requerido |
| `--inicio` | Puerto inicial del rango | 1 |
| `--fin` | Puerto final del rango | 1024 |
| `--comunes` | Escanear solo puertos conocidos | False |
| `--timeout` | Segundos de espera por puerto | 1.0 |
| `--hilos` | Hilos paralelos (1-500) | 100 |
| `--verbose` | Mostrar banner de servicios | False |

## 📊 Ejemplo de salida

```
=======================================================
  PORT SCANNER — Uso educativo y ético
=======================================================
  ⚠️  Solo escanear hosts propios o con permiso.
=======================================================

[*] Inicio: 2026-03-31 14:22:10
[*] Escaneando 192.168.1.1 — puertos 1 al 1024

  [ABIERTO] Puerto    22/tcp  →  SSH
  [ABIERTO] Puerto    80/tcp  →  HTTP
  [ABIERTO] Puerto   443/tcp  →  HTTPS

=======================================================
  RESUMEN DEL ESCANEO
=======================================================
  Host        : 192.168.1.1 (192.168.1.1)
  Puertos     : 3 abiertos encontrados
  Duración    : 4.31 segundos
```

## 📁 Estructura del proyecto

```
port-scanner/
├── port_scanner.py   # Script principal
└── README.md         # Este archivo
```

## 🤝 Contribuciones

¡Son bienvenidas! Podés abrir un issue o un pull request.

---

*Proyecto educativo — parte de mi portfolio de herramientas de seguridad en Python.*
