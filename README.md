# Fireworks E-commerce Website

Fully functional Django + Docker e-commerce website for selling fireworks.

## Quick Start (Docker)

1. Copy `.env.example` to `.env` and adjust values.
2. Build and start:

   ```bash
   docker compose build
   docker compose up -d
   ```

3. Run migrations and create superuser:

   ```bash
   docker compose exec web python manage.py migrate
   docker compose exec web python manage.py createsuperuser
   docker compose exec web python manage.py collectstatic --noinput
   ```

4. Open:

   - Site: http://localhost
   - Admin: http://localhost/admin
