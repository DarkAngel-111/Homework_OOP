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
        """Вычисляет среднюю оценку за домашние задания"""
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
        """Сравнение студентов по средней оценке за ДЗ (<)"""
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() < other._average_grade()

    def __le__(self, other):
        """Сравнение студентов по средней оценке за ДЗ (<=)"""
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() <= other._average_grade()

    def __eq__(self, other):
        """Сравнение студентов по средней оценке за ДЗ (==)"""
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
        """Вычисляет среднюю оценку за лекции"""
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
        """Сравнение лекторов по средней оценке за лекции (<)"""
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() < other._average_grade()

    def __le__(self, other):
        """Сравнение лекторов по средней оценке за лекции (<=)"""
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() <= other._average_grade()

    def __eq__(self, other):
        """Сравнение лекторов по средней оценке за лекции (==)"""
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



lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Петр', 'Петров')
reviewer = Reviewer('Сергей', 'Сергеев')
student1 = Student('Анна', 'Сидорова', 'Ж')
student2 = Student('Мария', 'Иванова', 'Ж')

student1.courses_in_progress += ['Python', 'Git']
student2.courses_in_progress += ['Python']
lecturer1.courses_attached += ['Python']
lecturer2.courses_attached += ['Git']
reviewer.courses_attached += ['Python']

student1.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer1, 'Python', 10)
student2.rate_lecture(lecturer1, 'Python', 8)

student1.rate_lecture(lecturer2, 'Git', 7)
student1.rate_lecture(lecturer2, 'Git', 9)

reviewer.rate_hw(student1, 'Python', 9)
reviewer.rate_hw(student1, 'Python', 10)
reviewer.rate_hw(student2, 'Python', 8)

student1.add_courses('Введение в программирование')

print("REVIEWER")
print(reviewer)
print("\nLECTURER 1")
print(lecturer1)
print("\nLECTURER 2")
print(lecturer2)
print("\nSTUDENT 1")
print(student1)
print("\nSTUDENT 2")
print(student2)

print("\nСРАВНЕНИЕ")
print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")
print(f"student1 < student2: {student1 < student2}")
print(f"student1 == student1: {student1 == student1}")