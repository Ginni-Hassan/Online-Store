# Super Store

A small Django storefront with responsive templates, a sample product collection, account sign-in, and a contact form that saves messages in SQLite.

## Run locally

1. Install Python 3.10 or newer.
2. From this folder, install Django:

   ```powershell
   py -m pip install -r requirements.txt
   ```

3. Create the local database:

   ```powershell
   py manage.py migrate
   ```

4. Start the development server:

   ```powershell
   py manage.py runserver
   ```

5. Open <http://127.0.0.1:8000/>.

Pages are available at `/`, `/store/`, `/about/`, `/contact/`, and `/login/`. To sign in locally, create an account with `py manage.py createsuperuser` and use those credentials at `/login/`. Contact form messages can be reviewed at `/admin/`.

The included secret key and development settings are for local development only. Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, and `DJANGO_ALLOWED_HOSTS` appropriately before deployment. The bag count is a browser-side demo and does not create orders.
