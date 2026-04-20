from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this'

# Sample portfolio data
PORTFOLIO_DATA = {
    'name': 'Your Name',
    'title': 'Full Stack Developer',
    'bio': 'I am a passionate developer with expertise in web development, creating innovative solutions to real-world problems.',
    'email': 'your.email@example.com',
    'phone': '+1 (555) 123-4567',
    'location': 'Your City, Country',
    'social_links': {
        'github': 'https://github.com/yourprofile',
        'linkedin': 'https://linkedin.com/in/yourprofile',
        'twitter': 'https://twitter.com/yourprofile'
    },
    'projects': [
        {
            'title': 'E-Commerce Platform',
            'description': 'A full-stack e-commerce platform built with Flask and React',
            'technologies': ['Flask', 'React', 'PostgreSQL', 'Stripe'],
            'link': 'https://github.com/yourprofile/ecommerce',
            'image': 'project1.jpg'
        },
        {
            'title': 'Task Management App',
            'description': 'A real-time task management application with team collaboration features',
            'technologies': ['Flask', 'SQLite', 'JavaScript', 'WebSockets'],
            'link': 'https://github.com/yourprofile/task-manager',
            'image': 'project2.jpg'
        },
        {
            'title': 'Weather Dashboard',
            'description': 'A responsive weather dashboard that displays real-time weather information',
            'technologies': ['Python', 'Flask', 'OpenWeatherMap API', 'Bootstrap'],
            'link': 'https://github.com/yourprofile/weather-app',
            'image': 'project3.jpg'
        }
    ],
    'skills': {
        'Backend': ['Python', 'Flask', 'Django', 'PostgreSQL', 'MongoDB'],
        'Frontend': ['HTML5', 'CSS3', 'JavaScript', 'React', 'Bootstrap'],
        'Tools': ['Git', 'Docker', 'AWS', 'Linux', 'REST APIs']
    },
    'experience': [
        {
            'position': 'Senior Developer',
            'company': 'Tech Company Inc.',
            'duration': '2022 - Present',
            'description': 'Led development of multiple full-stack applications, mentored junior developers'
        },
        {
            'position': 'Full Stack Developer',
            'company': 'StartUp Solutions',
            'duration': '2020 - 2022',
            'description': 'Developed and maintained web applications, worked with cross-functional teams'
        },
        {
            'position': 'Junior Developer',
            'company': 'Web Design Studios',
            'duration': '2019 - 2020',
            'description': 'Built responsive websites, learned best practices in web development'
        }
    ]
}


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html', data=PORTFOLIO_DATA)


@app.route('/about')
def about():
    """About page"""
    return render_template('about.html', data=PORTFOLIO_DATA)


@app.route('/projects')
def projects():
    """Projects page"""
    return render_template('projects.html', data=PORTFOLIO_DATA)


@app.route('/contact')
def contact():
    """Contact page"""
    return render_template('contact.html', data=PORTFOLIO_DATA)


@app.route('/api/contact', methods=['POST'])
def submit_contact():
    """API endpoint for contact form submission"""
    try:
        data = request.get_json()
        
        # Validate form data
        if not all(key in data for key in ['name', 'email', 'subject', 'message']):
            return jsonify({'success': False, 'error': 'Missing required fields'}), 400
        
        # Here you would typically save to a database or send an email
        # For now, we'll just return success
        print(f"Contact form submission: {data}")
        
        return jsonify({
            'success': True,
            'message': 'Your message has been sent successfully!'
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/cv')
def download_cv():
    """API endpoint to download CV"""
    # You would implement actual file download logic here
    return jsonify({'message': 'CV download feature - add your CV file here'})


@app.errorhandler(404)
def page_not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
