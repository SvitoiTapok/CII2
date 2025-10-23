import re
from contextlib import nullcontext

from swiplserver import PrologMQI, create_posix_path


def get_weapons_by_required_skill(prolog, skill):
    query = ''
    for i in skill:
        query += f'weapon_required_skill(X, {i}); '
    query = query[:-2] + '.'
    result = prolog.query(query)
    if result:
        return [i['X'] for i in result]
    else:
        return []


def get_locations_by_disposition(prolog, disposition):
    query = ''
    for i in disposition:
        query += f'location_disposition(X, {i}); '
    query = query[:-2] + '.'
    result = prolog.query(query)
    if result:
        return [i['X'] for i in result]
    else:
        return []


def get_locations_by_dangerous(prolog, dangerous):
    query = ''
    for i in dangerous:
        query += f'location_dangerous(X, {i}); '
    query = query[:-2] + '.'
    result = prolog.query(query)
    if result:
        return [i['X'] for i in result]
    else:
        return []


def get_weapons_by_type(prolog, wtype):
    query = ''
    for i in wtype:
        query += f'weapon(X, {i}); '
    query = query[:-2] + '.'
    result = prolog.query(query)
    if result:
        return [i['X'] for i in result]
    else:
        return []


def parse_request(request):
    facts = request.split(',')
    if len(facts) != 5:
        return ["Неправильное количество фактов! пожалуйста, введите 5 фактов, каждый из которых отделен запятой"]
    facts = list(map(lambda x: x.lower().strip(), facts))

    facts_list = [
        ["да", "нет"],
        ["спокойный", "агрессивный", "без разницы"],
        ["пешком", "на машине", "без разницы"],
        ["реже", "чаще", "без разницы"],
        ["вдали", "вблизи", "без разницы"]
    ]
    for i in range(5):
        if facts[i] not in facts_list[i]:
            return [f"Неправильное значение {i + 1} факта!"]
    return facts


def send_request(prolog):
    request = input(
        "Для прохождения текста ты должен ввести строку отвечающую на вопросы ниже(возможные ответы представлены в скобочках), после каждого ответа ставь запятую\n"
        "1. Играл ли ты в какие-нибудь шутеры до PUBG?(Да/Нет)\n"
        "2. Какой темп игры предпочитаешь? (спокойный, агрессивный, без разницы)\n"
        "3. Как ты больше любишь передвигаться (пешком, на машине, без разницы)\n"
        "4. Какой стиль стрельбы тебе больше нравиться: стрелять реже, но с большим уроном, или стрелять часто, но с меньшим уроном?(реже, чаще, без разницы)\n"
        "5. Тебе больше нравиться сражаться на дальней дистанции или вблизи? (вдали, вблизи, без разницы)\n")
    facts = parse_request(request)
    if len(facts) == 1:
        print(facts[0])
        return send_request(prolog)
    relation = [
        {
            "да": ["_"],
            "нет": ["low", "average"]
        },
        {
            "спокойный": ["middle", "low"],
            "агрессивный": ["hell", "high"],
            "без разницы": ["_"]
        },
        {
            "пешком": ["center", "edge"],
            "на машине": ["edge", "end_of_the_world"],
            "без разницы": ["_"]
        },
        {
            "реже": ["shv", "sv", "sg"],
            "чаще": ["mv", "pp"],
            "без разницы": ["_"]
        },
        {
            "вдали": ["mv", "sv"],
            "вблизи": ["shv", "pp", "sg"],
            "без разницы": ["_"]
        },
    ]
    weapons = get_weapons_by_required_skill(prolog, ["_"])
    locations = get_locations_by_disposition(prolog, ["_"])

    weapons = list(set(weapons) & set(get_weapons_by_required_skill(prolog, relation[0][facts[0]])))
    locations = list(set(locations) & set(get_locations_by_dangerous(prolog, relation[1][facts[1]])))
    locations = list(set(locations) & set(get_locations_by_disposition(prolog, relation[2][facts[2]])))
    weapons = list(set(weapons) & set(get_weapons_by_type(prolog, relation[3][facts[3]])))
    weapons = list(set(weapons) & set(get_weapons_by_type(prolog, relation[4][facts[4]])))

    return [weapons, locations]


def start():
    with PrologMQI() as mqi:
        with mqi.create_thread() as prolog:
            path = create_posix_path("./KB.pl")
            prolog.query(f'consult("{path}")')
            print(        "Приветствую на полях сражений, неизвестный игрок!\nЭтот тест поможет тебе узнать какая локация в игре PUBG на карте Эрангель тебе больше всего подойдет и "
        "какое оружие будет тебе по нраву\n")
            weapons, locations = send_request(prolog)
            print(
                f"Поздравляем с прохождением теста, вот список оружий которые вам подходят:\n{"\n".join(weapons)}\nИ вот список локаций, куда вы можете смело падать:\n{"\n".join(locations)}\nУдачи на полях сражений!")


if __name__ == "__main__":
    start()
