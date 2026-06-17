# Dance Verse 🕺💃

  **Find Your Perfect Dance Class Across India**

  Discover, compare, and book dance classes from Bharatnatyam to Hip Hop
  with Dance Verse - India's premier dance class finder platform.

  ![Dance Verse Screenshot](https://via.placeholder.com/800x400/ff6b6b/fffff
  f?text=Dance+Verse+Dance+Class+Finder)

  ## 🌟 Features

  - **🔍 Advanced Search**: Filter by state, city, dance style, and age
  group
  - **🗺️ Interactive Map**: View academy locations on a live map with
  Leaflet.js
  - **👥 User Accounts**: Register, login, logout, and manage your profile
  - **📅 Booking System**: Book demo or regular classes online
  - **⭐ Reviews & Ratings**: Read and submit reviews for academies
  - **📊 Dashboard**: View your booking history and upcoming classes
  - **🎯 Dance Style Quiz**: Find your perfect dance style with our fun quiz
  - **🏆 Verified Academies**: See which academies are verified and trusted
  - **📱 Responsive Design**: Works on mobile, tablet, and desktop

  ## 🛠️ Technology Stack

  ### Backend
  - **Python 3.x** - Core programming language
  - **Flask** - Web framework
  - **Flask-SQLAlchemy** - ORM for database operations
  - **Flask-Login** - User authentication management
  - **SQLite** - Development database

  ### Frontend
  - **HTML5/CSS3** - Structure and styling
  - **JavaScript (Vanilla)** - Interactive elements
  - **Font Awesome 6.5** - Icons
  - **Leaflet.js 1.9.4** - Interactive maps
  - **Google Fonts** - Playfair Display & Outfit typography

  ### Dev Tools
  - **Virtual Environment** (`venv`) - Isolated Python dependencies
  - **Environment Variables** (`.env`) - Configuration management
  - **Database Seeding** (`seed_india.py`) - Populates with 100+ Indian
  dance academies

  ## 📦 Installation & Setup

  ### Prerequisites
  - [Python 3.8+](https://www.python.org/downloads/) installed
  - [Git](https://git-scm.com/downloads) (optional, for version control)

  ### Step-by-Step Setup

  1. **Clone or download the project**
     ```bash
     # If you have the ZIP file, extract it to your desired location
     # Or if cloning from GitHub:
     git clone https://github.com/yourusername/danceverse.git
     cd danceverse

  2. Create and activate virtual environment
  # Create virtual environment
  python -m venv venv

  # Activate it
  # On Windows:
  venv\Scripts\activate
  # On Mac/Linux:
  source venv/bin/activate
  3. Install dependencies
  pip install -r requirements.txt
  4. Set up environment variables
    - Copy .env.example to .env (or edit the existing .env)
    - Get a free Google Maps API key from Google Cloud Console
  (https://console.cloud.google.com/)
    - Replace YOUR_GOOGLE_MAPS_API_KEY_HERE with your actual key:
  SECRET_KEY=danceverse-super-secret-2024
  GOOGLE_MAPS_KEY=your_actual_google_maps_key_here
  5. Initialize the database with sample data
  python seed_india.py
  5. This will populate your database with 100+ dance academies across
  India.
  6. Run the application
  python app.py
  7. Open in your browser
    - Visit: http://localhost:5000
    - Enjoy finding dance classes! 🎉

  📖 How to Use

  Finding Classes

  1. From the homepage, use the search bar to:
    - Select a state (e.g., Maharashtra, Delhi, Karnataka)
    - Enter a city (e.g., Mumbai, Bangalore, Delhi)
    - Choose a dance style (Bollywood, Bharatnatyam, Hip Hop, etc.)
    - Select age group if needed
  2. Click "Search" to see matching academies
  3. Use the map view to see academy locations geographically
  4. Click on any academy card to view details, classes, and reviews

  Booking a Class

  1. Find an academy and class you like
  2. Click "Book Class" on the class listing
  3. Login or register if prompted
  4. Select date and class type (demo or regular)
  5. Confirm your booking - you'll see it in your Dashboard!

  Taking the Dance Style Quiz

  1. Click "Take the Style Quiz →" on the homepage
  2. Answer 3 fun questions about your energy, music preference, and goals
  3. Get your personalized dance style recommendation
  4. Click "Find Classes →" to see academies teaching that style

  🗃️ Project Structure

  danceverse/
  ├── app.py                 # Main Flask application
  ├── requirements.txt       # Python dependencies
  ├── seed_india.py          # Database seeder (100+ Indian academies)
  ├── .env                   # Environment variables
  ├── .gitignore             # Git ignore rules
  ├── README.md              # This file!
  ├── instance/              # SQLite database location
  ├── static/                # CSS, JS, images
  │   ├── css/
  │   │   └── style.css      # Custom styles
  │   └── js/
  │       └── main.js        # Custom JavaScript
  ├── templates/             # HTML templates
  │   ├── base.html          # Base layout
  │   ├── index.html         # Homepage with hero section
  │   ├── search.html        # Search results with map
  │   ├── academy.html       # Academy detail page
  │   ├── booking.html       # Class booking form
  │   ├── dashboard.html     # User booking history
  │   ├── login.html         # Login form
  │   └── register.html      # Registration form
  └── venv/                  # Virtual environment (not tracked in git)

  📱 Responsive Design Breakpoints

  - Mobile: < 768px - Stacked layout, touch-friendly controls
  - Tablet: 768px - 1024px - Two-column layout for search results
  - Desktop: > 1024px - Full three-column layout with filters, results, and
  map

  💾 Database Models

  The application uses SQLAlchemy with these core models:

  - User: Stores user profiles, authentication, and bookings
  - Academy: Dance schools/centers with location, contact, and rating info
  - DanceClass: Specific classes offered by academies (style, timing, fees)
  - Booking: User reservations for classes
  - Review: User reviews and ratings for academies

  🚀 Deployment

  To deploy this application:

  Option 1: Local Development (Already covered above)

  Follow the installation steps to run locally.

  Option 2: Production Server

  1. Use a WSGI server like Gunicorn:
  pip install gunicorn
  gunicorn -w 4 -b 0.0.0.0:5000 app:app
  2. Set debug=False in app.py
  3. Use a production-ready database like PostgreSQL
  4. Set proper SECRET_KEY in environment variables
  5. Consider using a reverse proxy like Nginx

  🤝 Contributing

  We welcome contributions to make Dance Verse better! Here's how you can
  help:

  1. Fork the repository
  2. Create a feature branch: git checkout -b feature/amazing-feature
  3. Make your changes
  4. Commit your changes: git commit -m 'Add amazing feature'
  5. Push to branch: git push origin feature/amazing-feature
  6. Open a Pull Request

  Contribution Guidelines

  - Follow the existing code style
  - Add tests for new functionality
  - Update documentation as needed
  - Keep commits focused and descriptive

  📄 License

  This project is licensed under the MIT License - see the LICENSE file for
  details.

  🙏 Acknowledgments

  - Flask (https://flask.palletsprojects.com/) - The web framework
  - Leaflet.js (https://leafletjs.com/) - For interactive maps
  - Font Awesome (https://fontawesome.com/) - For beautiful icons
  - Google Fonts (https://fonts.google.com/) - For typography
  - Unsplash contributors - For amazing dance photography
  - All the dance academies across India that inspire this project

  📞 Support & Contact

  If you have questions, suggestions, or want to report an issue:

  1. Check existing issues on GitHub first
  2. Open a new issue with details about your question or problem
  3. For urgent support: Reach out through the contact form in the app

  ---
  Made with ❤️ for dance lovers across India
  Find your rhythm. Book your class. Dance your heart out. 🎶

  ---
  Last updated: June 2026