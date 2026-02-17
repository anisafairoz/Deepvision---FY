from app import create_app
from db.models import db

app = create_app()

def init_db():
    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        print("Database initialized successfully.")
        
        # Create default admin if not exists
        from db.models import User
        from werkzeug.security import generate_password_hash
        
        if not User.query.filter_by(username='admin').first():
            print("Creating default admin user...")
            admin = User(
                username='admin', 
                password_hash=generate_password_hash('admin123'),
                role='admin'
            )
            db.session.add(admin)
            db.session.commit()
            print("Admin user created (admin/admin123).")

        # Create default Video Source
        from db.models import VideoSource
        if not VideoSource.query.first():
            print("Creating default video source...")
            default_source = VideoSource(
                name='Main Camera',
                source_url='0',
                is_active=True
            )
            db.session.add(default_source)
            db.session.commit()
            print("Default video source created.")

if __name__ == '__main__':
    init_db()
