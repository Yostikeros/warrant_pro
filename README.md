# warrant_pro

Base de backend en Django con enfoque multiempresa.

## Apps iniciales

- `core`
- `empresas`
- `solicitudes`
- `warrants`
- `reportes`

## Configuracion

- Settings separados en `config/settings/`
- `config.settings.local` para desarrollo local
- SQLite por defecto
- PostgreSQL activado automaticamente cuando `POSTGRES_DB` tiene valor

## Comandos sugeridos

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
pip install -r requirements\dev.txt
python manage.py migrate
python manage.py runserver
```
