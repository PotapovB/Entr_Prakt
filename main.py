from dataclasses import dataclass
from operator import attrgetter


@dataclass
class Student:
    name: str
    age: int

    def __str__(self):
        return f'{self.name}, {self.age} лет'


def get_student_list() -> list[Student]:
    result: list[Student] = []
    while True:
        print(f'Введите фамилию студента и его возраст через пробел ("стоп" для остановки): ', end='')
        inp = input()
        if inp == 'стоп':
            break

        data = inp.split()
        result.append(Student(data[0], int(data[1])))
    return result


def print_stats(students: list[Student]):
    if not students:
        print('Список студентов пуст')
        return
    get_age = attrgetter('age')
    print(f'\nСамый младший: {min(students, key=get_age)}')
    print(f'Самый старший: {max(students, key=get_age)}')
    print(f'Средний возраст группы: {sum(map(get_age, students)) / len(students):.2f}')


def alpha_sort(students: list[Student]) -> list[Student]:
    get_name = attrgetter('name')
    return sorted(students, key=get_name)


def enumerate_print(students) -> None:
    for i, st in enumerate(students):
        print(f'[{i+1}]: {st}')


def search_by_name(students, name) -> Student or None:
    hashmap = {st.name: st for st in students}
    if name in hashmap.keys():
        return hashmap[name]
    else:
        return None


def main():
    students: list[Student] = get_student_list()

    print('\nСписок студентов:')
    enumerate_print(students)

    print_stats(students)

    print('\nОтсортированные по алфавиту:')
    alpha_sorted = alpha_sort(students)
    enumerate_print(alpha_sorted)

    print('\nПоиск по имени: ', end='')
    search_name = input().title()
    found_student = search_by_name(students, search_name)
    if found_student is not None:
        print(f'Найденный студент: {found_student}')
    else:
        print('Студент по данному имени не найден')


if __name__ == '__main__':
    main()