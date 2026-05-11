Youtube: https://www.youtube.com/watch?v=l0QEGvAX8rU

lol i just know that URL is Uniform Resource locator
& API is Application Programming Interface

*setup bash scrpting*
1. python -m venv venv
2. venv\Scripts\activate  or .\venv\Scripts\Activate.ps1 for powershell
3. pip install django or python -m pip install django for powershell
4. django-admin startproject myapp .
   -django-admin startproject (followed by the name of entire project)(need space before '.')
   -manage is a standar boiler plate coming from Django, will allow everything go together and flow
   -if open the myapp
   -inside setting contain all settings, database configuration or any installed apps
   -urls, allows us to have an admin dashboard when we launch the application
   -wsgi & asgi will hep to deploy the project
   -everything is setup!

-project start (imagine we have big website which has store and blog)
5. python manage.py startapp blog

-tying everything to Django project
6. python manage.py makemigrations (make migrations)
7. python manage.py migrate

-in order to create the dashboard we need to create a superuser
8. python manage.py createsuperuser
9. python manage.py runserver         -----------------Note this is to run the program!!!!---------------
-to add information to make sure everything work corrently + "/admin" in url

-anytime kill the terminal or make chnage to your model it will affecting the database, we need to migrate does changes
10. python manage.py makemigrations (check the changes)
11. python manage.py migrate (migrate the changes)

Bootstrap!
-https://getbootstrap.com/ use as reference bootstap to design html file. has a lot built in components
 go to "Docs" and go to "Include Bootstrap’s CSS and JS" and copy the link "<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB" crossorigin="anonymous">"
 and <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js" integrity="sha384-FKyoEForCGlyvwx9Hj09JcYn3nv7wiPVlz7YYwJrWVcXK/BmnVDxM+D2scQbITxI" crossorigin="anonymous"></script>

12. clear (to clear the terminal)

-RGB color


