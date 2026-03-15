from django.shortcuts import render


def index(request):
    return render(request, 'main/index.html')


def page1(request):
    return render(request, 'main/page1.html')


def page2(request):
    return render(request, 'main/page2.html')


def page3(request):
    return render(request, 'main/page3.html')


def task8(request):
    result = None
    error = None
    records_input = ''
    day_input = ''

    if request.method == 'POST':
        records_input = request.POST.get('records', '').strip()
        day_input = request.POST.get('day', '').strip().lower()

        if not records_input or not day_input:
            error = 'Пожалуйста, заполните оба поля.'
        else:
            try:
                total_hours = 0
                entries = records_input.split('|')
                for entry in entries:
                    parts = entry.strip().split(',')
                    if len(parts) == 3:
                        name = parts[0].strip()
                        day = parts[1].strip().lower()
                        hours = int(parts[2].strip())
                        if day == day_input:
                            total_hours += hours
                result = total_hours
            except ValueError:
                error = 'Ошибка: проверьте формат ввода данных. Часы переработки должны быть числом.'

    return render(request, 'main/task8.html', {
        'result': result,
        'error': error,
        'records_input': records_input,
        'day_input': day_input,
    })


def task9(request):
    student = {
        'name': 'Шипова Ксения Анатольевна',
        'email': 'kashipova@edu.hse.ru',
        'phone': '+7 965 123 7398',
        'photo': 'Шипова Ксения Анатольевна.jpg',
    }

    program = {
        'name': 'Медиакоммуникации',
        'description': (
            'Институт медиа НИУ ВШЭ первым в России запустил программу бакалавриата '
            'по стандарту «Медиакоммуникации». От других вузов и школ, которые реализуют '
            'данное направление, нас отличает наш опыт — Институт медиа с 2015 года '
            'осуществляет успешную подготовку специалистов в сфере медиакоммуникаций. '
            'Об этом свидетельствует высокий спрос среди работодателей на выпускников '
            'Института медиа. В разработке учебного плана принимают участие признанные '
            'лидеры медиаиндустрии, которые входят в Академический совет программы '
            '«Медиакоммуникации». '
            'Сегодня медиа — это не только печатная пресса, фотография, кино, радио, '
            'телевидение, но и мобильные приложения, компьютерные игры, электронные '
            'книги, технологии виртуальной и дополненной реальности, социальные сети '
            'и многое другое. Образовательная программа НИУ ВШЭ «Медиакоммуникации» '
            'направлена на обучение будущих архитекторов медиапространства, '
            'универсальных специалистов медиасистем, владеющих не только творческими '
            'и технологическими методами, но и управленческими навыками.'
        ),
    }

    manager = {
        'name': 'Куманева Ирина Петровна',
        'email': 'ikumaneva@hse.ru',
        'photo': 'Куманева Ирина Петровна.jpg',
        'role': 'Руководитель программы',
    }

    administrator = {
        'name': 'Руднева Дарья Сергеевна',
        'email': 'dsrudneva@hse.ru',
        'photo': 'Руднева Дарья Сергеевна.jpg',
        'role': 'Менеджер программы',
    }

    classmates = [
        {
            'name': 'Пономарева Валерия Олеговна',
            'email': 'vaolponomareva@edu.hse.ru',
            'phone': '+7 919 155 1553',
            'photo': 'Пономарева Валерия Олеговна.jpg',
        },
        {
            'name': 'Путилова Александра Павловна',
            'email': 'apputilova@edu.hse.ru',
            'phone': '+7 906 067 2191',
            'photo': 'Путилова Александра Павловна.jpg',
        },
    ]

    return render(request, 'main/task9.html', {
        'student': student,
        'program': program,
        'manager': manager,
        'administrator': administrator,
        'classmates': classmates,
    })
