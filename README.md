# Tienda de Cómics

## Integrante

Nicolás Meneses - INACAP
Programación Back End - TI3041

## URL pública

https://nicolasmeneses.pythonanywhere.com/

## Descripción

Tienda de cómics desarrollada con Django, con registro de usuarios, reservas, control de stock, API REST y autenticación JWT.

## Instalación local

```powershell
git clone https://github.com/Causet009/EVA3Nicolas_Meneses-.git
cd EVA3Nicolas_Meneses-
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Generar una clave secreta:

```powershell
.\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Guardar la clave generada en SECRET_KEY dentro de .env.

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

URL local: http://127.0.0.1:8000/

## Usuarios de prueba

| Usuario | Rol |
|---|---|
| admin | Administrador |
| tienda | Staff |
| cliente1 | Cliente |
| cliente2 | Cliente |

Contraseñas de demostración: las indicadas en la pauta del taller.

## API REST

| Método | Ruta | Token |
|---|---|---|
| GET | /api/ | No |
| GET | /api/editoriales/ | No |
| GET | /api/comics/ | No |
| GET | /api/comics/3/ | No |
| GET | /api/comics/?editorial=1 | No |
| GET | /api/comics/?buscar=avengers | No |
| POST | /api/token/ | No |
| POST | /api/token/refresh/ | No |
| GET | /api/reservas/ | Sí |
| GET | /api/reservas/5/ | Sí |
| POST | /api/reservas/ | Sí |
| PATCH | /api/comics/3/ | Sí, staff |

## Ejemplos con curl

Ejecutar desde Bash, usando las rutas de la tabla.

```bash
curl http://127.0.0.1:8000/api/comics/
```

```bash
curl -X POST http://127.0.0.1:8000/api/token/ -H "Content-Type: application/json" -d '{"username":"cliente1","password":"CONTRASEÑA"}'
```

```bash
curl -X POST http://127.0.0.1:8000/api/token/refresh/ -H "Content-Type: application/json" -d '{"refresh":"TOKEN_REFRESH"}'
```

```bash
curl http://127.0.0.1:8000/api/reservas/ -H "Authorization: Bearer TOKEN"
```

```bash
curl -X POST http://127.0.0.1:8000/api/reservas/ -H "Authorization: Bearer TOKEN" -H "Content-Type: application/json" -d '{"comic":3,"rut":"12.345.678-5","cantidad":1}'
```

```bash
curl -X PATCH http://127.0.0.1:8000/api/comics/3/ -H "Authorization: Bearer TOKEN_STAFF" -H "Content-Type: application/json" -d '{"stock":10}'
```

## Despliegue

PythonAnywhere, HTTPS y variables de entorno.

## Uso de IA

Ver USO_IA.md.