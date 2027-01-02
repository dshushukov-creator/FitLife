# Проект FitLife - MVP версия 1.0

# импорт модулей
import io
import sys
from typing import Union, cast

from colorama import Fore, Style

# принудительно переключаем stdout/stderr на UTF-8,
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# константы
RED = Fore.RED
YELLOW = Fore.YELLOW
GREEN = Fore.GREEN
BRIGHT = Style.BRIGHT
RESET = Style.RESET_ALL
GREETING_TEXT = (
    f"{RED}{BRIGHT}"
    f"FIT/life КОНТРОЛЬ МАССЫ ТЕЛА"
    f"{RESET}\n"
    f"Добро пожаловать!\n"
)
NAME: str = "name"
AGE: str = "age"
WEIGHT: str = "weight"
HEIGHT: str = "height"


# Функции
def greeting(greeting_text: str) -> None:
    """Функция вывода приветствия на экран"""
    print(greeting_text)


def _ask_name() -> str:
    """Ввод имени"""
    return input("Пожалуйста введите ваше имя: ").strip().title()


def _ask_age() -> int:
    """Ввод возраста"""
    while True:
        try:
            return int(input("Введите ваш возраст: "))
        except ValueError:
            print("Ошибка! Введите целое число.")


def _ask_weight() -> float:
    """Ввод веса в кг"""
    while True:
        try:
            weight = input("Введите ваш вес в [кг]: ").replace(",", ".")
            return round(float(weight), 2)
        except ValueError:
            print("Ошибка! Введите число.")


def _ask_height() -> float:
    """Ввод роста в м"""
    while True:
        try:
            height = input("Введите ваш рост в [м]: ").replace(",", ".")
            return round(float(height), 2)
        except ValueError:
            print("Ошибка! Введите число.")


def get_user_information(request: str) -> Union[str, int, float]:
    """Запрашивает информацию у пользователя по запрошенному индексу"""
    if request == NAME:
        return _ask_name()
    elif request == AGE:
        return _ask_age()
    elif request == WEIGHT:
        return _ask_weight()
    elif request == HEIGHT:
        return _ask_height()
    else:
        raise ValueError(f"Неизвестный запрос: '{request}'")


def get_body_metrics(user_weight: float,
                     user_height: float,) -> tuple[float, float]:
    """Функция расчета ИМТ и потребления воды"""
    bmi = round(user_weight / (user_height ** 2), 1)
    water_needed = round(user_weight * 30, 2)
    return bmi, water_needed


# Код данной функции сгенерирован ИИ
def get_bmi_category(bmi: float) -> str:
    """Оценивает ИМТ по шкале ВОЗ."""
    if bmi < 16.0:
        return (
            f"{RED}Выраженный дефицит массы тела.{RESET}\n"
            f"💡 Рекомендуется обратиться к врачу."
        )
    if bmi < 18.5:
        return (
            f"{YELLOW}Недостаточная масса тела.{RESET}\n"
            f"💡 Пересмотрите рацион и обратитесь "
            f"к специалисту."
        )
    if bmi < 25.0:
        return (
            f"{GREEN}Норма.{RESET}\n"
            f"💡 Отличный результат! Поддерживайте "
            f"текущий образ жизни."
        )
    if bmi < 30.0:
        return (
            f"{YELLOW}Избыточная масса тела.{RESET}\n"
            f"💡 Увеличьте физическую активность "
            f"и скорректируйте питание."
        )
    if bmi < 35.0:
        return (
            f"{RED}Ожирение I степени.{RESET}\n"
            f"💡 Рекомендуется консультация "
            f"эндокринолога или диетолога."
        )
    if bmi < 40.0:
        return (
            f"{RED}Ожирение II степени.{RESET}\n"
            f"💡 Обратитесь к врачу для составления "
            f"плана снижения веса."
        )
    return (
        f"{RED}Ожирение III степени.{RESET}\n"
        f"💡 Требуется обязательная медицинская помощь."
    )


def print_body_metrics(user_name: str,
                       user_age: int,
                       user_weight: float,
                       user_height: float,
                       bmi: float,
                       water_needed: float,) -> None:
    """Вывод информации и итоговых результатов на экран"""
    print("=" * 60)
    water_line = (
        f"{water_needed} мл или "
        f"{round(water_needed / 1000, 1)} л."
    )
    bmi_category = get_bmi_category(bmi)
    print(
        f"\nВы ввели следующую информацию:\n"
        f"Имя      : {user_name}.\n"
        f"Возраст  : {user_age} лет.\n"
        f"Вес      : {user_weight} кг.\n"
        f"Рост     : {user_height} м.\n"
        f"\n"
        f"Индекс массы тела составляет: {bmi} кг/м2.\n"
        f"Оценка ИМТ по шкале ВОЗ:\n{bmi_category}\n"
        f"Минимальная норма потребления воды составляет: "
        f"{water_line}"
    )


if __name__ == "__main__":
    greeting(GREETING_TEXT)
    user_name = cast(str, get_user_information(NAME))
    user_age = cast(int, get_user_information(AGE))
    user_weight = cast(float, get_user_information(WEIGHT))
    user_height = cast(float, get_user_information(HEIGHT))

    bmi, water_needed = get_body_metrics(user_weight, user_height)

    print_body_metrics(
        user_name,
        user_age,
        user_weight,
        user_height,
        bmi,
        water_needed,
    )
    print("Расчет окончен. Будьте здоровы!")
