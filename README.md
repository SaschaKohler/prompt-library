# Prompt Library

## Beschreibung

Prompt Library ist eine Django-Webanwendung zur Verwaltung von benutzergenerierten Prompts, Kategorien, Kommentaren und Benutzerkonten. Sie besteht aus mehreren Django-Apps: accounts (Benutzerauthentifizierung und Profile), prompts (CRUD für Prompts mit Favoriten), categories (Organisation von Prompts) und comments (Benutzerkommentare zu Prompts). Das Projekt verwendet Standard-Django-Funktionen wie Modelle, Views, Templates, Formulare und Migrationen.

## Features

- **Benutzerverwaltung**: Registrierung, Anmeldung, Profile und Authentifizierung.
- **Prompt-Management**: Erstellen, Bearbeiten, Löschen und Favorisieren von Prompts.
- **Kategorien**: Organisieren von Prompts in Kategorien.
- **Kommentare**: Benutzer können Kommentare zu Prompts hinterlassen.
- **Admin-Panel**: Vollständiges Django-Admin für die Verwaltung.
- **Lokalisierung**: Unterstützung für deutsche Sprache (und andere).
- **Responsive Design**: Verwendet Tailwind CSS für modernes Styling.

## Projektstruktur

- `accounts/`: App für Benutzerauthentifizierung und Profile.
- `prompts/`: App für Prompt-CRUD und Favoriten.
- `categories/`: App für Kategorienverwaltung.
- `comments/`: App für Kommentare.
- `prompt_library/`: Haupteinstellungen und Konfiguration.
- `templates/`: HTML-Templates.
- `static/`: CSS, JS und andere statische Dateien.
- `migrations/`: Datenbankmigrationen.
- `locale/`: Übersetzungsdateien.

## Technologien

- **Backend**: Django (Python)
- **Frontend**: HTML, CSS (Tailwind), JavaScript
- **Datenbank**: SQLite (Standard), konfigurierbar für PostgreSQL/MySQL
- **Abhängigkeiten**: Verwaltet mit uv oder pip
- **Styling**: Tailwind CSS
- **Lokalisierung**: Django i18n

## Installation

1. Klone das Repository:
   ```
   git clone <repository-url>
   cd prompt-library
   ```

2. Erstelle eine virtuelle Umgebung:
   ```
   python -m venv venv
   source venv/bin/activate  # Auf Windows: venv\Scripts\activate
   ```

3. Installiere die Abhängigkeiten:
   ```
   pip install -r requirements.txt
   ```

4. Führe die Migrationen aus:
   ```
   python manage.py migrate
   ```

5. Erstelle einen Superuser:
   ```
   python manage.py createsuperuser
   ```

6. Starte den Entwicklungsserver:
   ```
   python manage.py runserver
   ```

## Verwendung

- Besuche `http://localhost:8000` im Browser, um die Anwendung zu verwenden.
- Verwende das Admin-Panel unter `http://localhost:8000/admin/` mit den Superuser-Anmeldedaten.

## Tests

Führe die Tests mit folgendem Befehl aus:

```
python manage.py test
```

## Bereitstellung

Für die Produktionsbereitstellung:

1. Konfiguriere die Einstellungen in `prompt_library/settings.py` für Produktion (z.B. DEBUG=False, sichere SECRET_KEY).
2. Verwende einen WSGI-Server wie Gunicorn.
3. Richte eine Datenbank wie PostgreSQL ein.
4. Sammle statische Dateien: `python manage.py collectstatic`.
5. Konfiguriere einen Webserver wie Nginx.

## API

Die Anwendung bietet REST-API-Endpunkte für Prompts, Kategorien und Kommentare (falls implementiert).

## Autoren

- Sascha Kohler

## Danksagungen

Danke an die Django-Community für das großartige Framework.

## Beitragen

Beiträge sind willkommen! Bitte erstelle ein Issue oder einen Pull-Request.

## Lizenz

Dieses Projekt ist unter der MIT-Lizenz lizenziert.