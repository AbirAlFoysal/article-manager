# Articles Django App

A Django application for creating and managing interactive articles with multimedia content support.

## Features

- **Article Management**: Create, edit, and publish articles with rich text content
- **Multimedia Integration**: Support for images, audio files, videos, and YouTube embeds
- **Interactive Home Page**: View articles with clickable multimedia buttons that open modal previews
- **Rich Text Editor**: WYSIWYG editor with formatting options and link insertion
- **File Uploads**: Upload images, audio, and video files directly through the admin interface
- **Responsive Design**: Mobile-friendly interface with modern UI
- **Term Highlighting**: Highlight important terms in article content using `[[term]]` syntax
- **Accordion Sections**: Expandable content sections for additional information

## Installation

### Prerequisites

- Python 3.8+
- Django 4.0+
- Pillow (for image processing)
- Redis (for channels/WebSocket support, if using real-time features)

### Setup

1. Clone or copy the project to your desired location:
   ```bash
   cd G:/python/office_works/mysoftake
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. Create a superuser (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

5. Start the development server:
   ```bash
   python manage.py runserver
   ```

6. Access the application:
   - Home page: `http://127.0.0.1:8000/`
   - Manage articles: `http://127.0.0.1:8000/manage/`
   - Admin panel: `http://127.0.0.1:8000/pi-360-admin-panel/`

## Usage

### Creating Articles

1. Navigate to `/manage/` to access the article management interface
2. Fill in the article details:
   - **Title**: Article headline
   - **Summary**: Brief description
   - **Body**: Main content (use the rich text editor)
   - **Upload Files**: Add image, audio, or video files
   - **Publish**: Check to make the article visible on the home page
   - **Featured**: Mark as the default article shown on home page

### Viewing Articles

- Visit the home page to see published articles
- Click on multimedia buttons (Image, Audio, Video, YouTube) to open modal previews
- Use the sidebar to navigate between articles
- Expand accordion sections for additional content

### Article Content Features

- **Rich Text Formatting**: Bold, italic, underline, lists, headings, quotes
- **Links**: Insert hyperlinks in the article body
- **Term Highlighting**: Use `[[term]]` syntax to highlight important terms
- **Multimedia Resources**: Attach files or links for interactive learning

## Project Structure

```
articles/
├── apps/
│   └── articles/
│       ├── admin.py              # Django admin configuration
│       ├── apps.py               # App configuration
│       ├── forms.py              # Article forms
│       ├── models/
│       │   └── article_models.py # Article model with multimedia fields
│       ├── templates/
│       │   └── articles/
│       │       ├── home.html     # Home page template
│       │       └── manage.html   # Article management template
│       ├── templatetags/
│       │   └── articles_extras.py # Template filters for highlighting
│       ├── urls.py               # URL routing
│       └── views/
│           └── article_views.py  # View logic
├── config/                       # Django project settings
├── media/                        # Uploaded files storage
├── static/                       # Static files (CSS, JS)
├── templates/                    # Base templates
└── requirements.txt              # Python dependencies
```

## Technologies Used

- **Backend**: Django 4.0+, Python 3.8+
- **Database**: SQLite (default) or PostgreSQL/MySQL
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Rich Text Editor**: Custom WYSIWYG editor with execCommand API
- **File Handling**: Django's FileField and ImageField
- **Modal System**: Vanilla JavaScript modal implementation
- **Responsive Design**: CSS Grid and Flexbox

## Configuration

### Media Files

Uploaded files are stored in the `media/` directory:
- Images: `media/articles/images/`
- Audio: `media/articles/audio/`
- Video: `media/articles/video/`

### Settings

Key settings in `config/settings/base.py`:
- `MEDIA_URL` and `MEDIA_ROOT` for file serving
- `STATIC_URL` and `STATIC_ROOT` for static files
- Database configuration
- Installed apps and middleware

## API Endpoints

- `GET /` - Home page with article display
- `GET /manage/` - Article management interface
- `POST /manage/` - Create/update articles
- `GET /manage/?edit=<uuid>` - Edit specific article

## Development

### Adding New Features

1. Update the `Article` model in `models/article_models.py`
2. Modify forms in `forms.py` if needed
3. Update views in `views/article_views.py`
4. Modify templates in `templates/articles/`
5. Run migrations for model changes

### Testing

```bash
python manage.py test
```

### Static Files

Collect static files for production:
```bash
python manage.py collectstatic
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions or issues, please check the Django documentation or create an issue in the repository.