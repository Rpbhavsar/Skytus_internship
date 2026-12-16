from django.shortcuts import render


def home(request):

    items = [
        {
            'name': 'Python',
            'description': 'Python is a popular programming language used for web development and data science.',
            'available': True
        },
        {
            'name': 'Django',
            'description': 'Django is a powerful Python web framework used to build secure websites quickly.',
            'available': True
        },
        {
            'name': 'Java',
            'description': 'Java is an object oriented programming language used to develop applications.',
            'available': False
        }
    ]

    return render(request, 'home.html', {'items': items})