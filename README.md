# Company Website - Django

## Run
```bash
python -m venv venv
# Windows: venv\\Scripts\\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/

Edit company details, services, certifications and content cards in `website/views.py`.
Replace the placeholder logo and enquiry URL with your company's actual details.
