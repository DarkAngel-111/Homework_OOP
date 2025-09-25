class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка'
        if course not in self.courses_in_progress:
            return 'Ошибка'
        if course not in lecturer.courses_attached:
            return 'Ошибка'
        if course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]

    def _average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg_grade = self._average_grade()
        courses_in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'Нет курсов'
        finished_courses = ', '.join(self.finished_courses) if self.finished_courses else 'Нет курсов'

        return f"Имя: {self.name}\nФамилия: {self.surname}\n" \
               f"Средняя оценка за домашние задания: {avg_grade:.1f}\n" \
               f"Курсы в процессе изучения: {courses_in_progress}\n" \
               f"Завершенные курсы: {finished_courses}"

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() < other._average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() <= other._average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() == other._average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg_grade = self._average_grade()
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {avg_grade:.1f}"

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() < other._average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() <= other._average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() == other._average_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if not isinstance(student, Student):
            return 'Ошибка'
        if course not in self.courses_attached:
            return 'Ошибка'
        if course not in student.courses_in_progress:
            return 'Ошибка'
        if course in student.grades:
            student.grades[course].append(grade)
        else:
            student.grades[course] = [grade]

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


# ФУНКЦИИ ДЛЯ ПОДСЧЕТА СРЕДНИХ ОЦЕНОК:

def average_hw_grade_for_course(students, course_name):
    """
    Подсчет средней оценки за домашние задания по всем студентам в рамках конкретного курса
    """
    total_grades = []
    for student in students:
        if course_name in student.grades:
            total_grades.extend(student.grades[course_name])

    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)


def average_lecture_grade_for_course(lecturers, course_name):
    """
    Подсчет средней оценки за лекции всех лекторов в рамках курса
    """
    total_grades = []
    for lecturer in lecturers:
        if course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])

    if not total_grades:
        return 0
    return sum(total_grades) / len(total_grades)


# СОЗДАЕМ ЭКЗЕМПЛЯРЫ КЛАССОВ:

# 2 лектора
lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Петр', 'Петров')

# 2 проверяющих
reviewer1 = Reviewer('Сергей', 'Сергеев')
reviewer2 = Reviewer('Анна', 'Андреева')

# 2 студента
student1 = Student('Мария', 'Сидорова', 'Ж')
student2 = Student('Алексей', 'Кузнецов', 'М')

# НАСТРАИВАЕМ КУРСЫ:

# Лекторы прикреплены к курсам
lecturer1.courses_attached += ['Python', 'Git']
lecturer2.courses_attached += ['Python', 'Java']

# Проверяющие прикреплены к курсам
reviewer1.courses_attached += ['Python', 'Git']
reviewer2.courses_attached += ['Python', 'Java']

# Студенты изучают курсы
student1.courses_in_progress += ['Python', 'Git']
student2.courses_in_progress += ['Python', 'Java']

# Завершенные курсы
student1.add_courses('Введение в программирование')
student2.add_courses('Английский для IT')

# ВЫЗЫВАЕМ ВСЕ МЕТОДЫ:

print("ВЫСТАВЛЯЕМ ОЦЕНКИ ЛЕКТОРАМ")

# Студенты оценивают лекторов
print(student1.rate_lecture(lecturer1, 'Python', 9))
print(student1.rate_lecture(lecturer1, 'Python', 10))
print(student1.rate_lecture(lecturer1, 'Git', 8))
print(student2.rate_lecture(lecturer1, 'Python', 9))

print(student1.rate_lecture(lecturer2, 'Python', 7))
print(student2.rate_lecture(lecturer2, 'Python', 8))
print(student2.rate_lecture(lecturer2, 'Java', 9))

print("\n ВЫСТАВЛЯЕМ ОЦЕНКИ ЗА ДОМАШНИЕ ЗАДАНИЯ")

# Проверяющие оценивают студентов
print(reviewer1.rate_hw(student1, 'Python', 9))
print(reviewer1.rate_hw(student1, 'Python', 10))
print(reviewer1.rate_hw(student1, 'Git', 8))
print(reviewer2.rate_hw(student1, 'Python', 9))

print(reviewer1.rate_hw(student2, 'Python', 7))
print(reviewer2.rate_hw(student2, 'Python', 8))
print(reviewer2.rate_hw(student2, 'Java', 9))

print("\nПРОВЕРЯЕМ МАГИЧЕСКИЕ МЕТОДЫ __str__")

print("Лектор 1:")
print(lecturer1)
print("\nЛектор 2:")
print(lecturer2)

print("\nПроверяющий 1:")
print(reviewer1)
print("\nПроверяющий 2:")
print(reviewer2)

print("\nСтудент 1:")
print(student1)
print("\nСтудент 2:")
print(student2)

print("\nПРОВЕРЯЕМ СРАВНЕНИЕ")

print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")
print(f"student1 < student2: {student1 < student2}")
print(f"student1 == student2: {student1 == student2}")

print("\nТЕСТИРУЕМ ФУНКЦИИ ДЛЯ ПОДСЧЕТА СРЕДНИХ ОЦЕНОК")

# Списки для функций
students_list = [student1, student2]
lecturers_list = [lecturer1, lecturer2]

# Средние оценки за курсы
python_hw_avg = average_hw_grade_for_course(students_list, 'Python')
git_hw_avg = average_hw_grade_for_course(students_list, 'Git')
java_hw_avg = average_hw_grade_for_course(students_list, 'Java')

python_lecture_avg = average_lecture_grade_for_course(lecturers_list, 'Python')
git_lecture_avg = average_lecture_grade_for_course(lecturers_list, 'Git')
java_lecture_avg = average_lecture_grade_for_course(lecturers_list, 'Java')

print(f"Средняя оценка за ДЗ по курсу Python: {python_hw_avg:.1f}")
print(f"Средняя оценка за ДЗ по курсу Git: {git_hw_avg:.1f}")
print(f"Средняя оценка за ДЗ по курсу Java: {java_hw_avg:.1f}")

print(f"Средняя оценка за лекции по курсу Python: {python_lecture_avg:.1f}")
print(f"Средняя оценка за лекции по курсу Git: {git_lecture_avg:.1f}")
print(f"Средняя оценка за лекции по курсу Java: {java_lecture_avg:.1f}")

print("\nПРОВЕРКА ОШИБОЧНЫХ СИТУАЦИЙ")

# Проверяем обработку ошибок
print("Оценка не-лектора:", student1.rate_lecture(reviewer1, 'Python', 5))
print("Оценка за неправильный курс:", student1.rate_lecture(lecturer1, 'Java', 5))
print("Оценка не-студента:", reviewer1.rate_hw(lecturer1, 'Python', 5))