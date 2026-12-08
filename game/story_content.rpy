# game/story_content.rpy
# ---------------------------------------------------------------------------
# ЭТО ЕДИНСТВЕННЫЙ ФАЙЛ, КОТОРЫЙ ВАМ НУЖНО РЕДАКТИРОВАТЬ ПОД СЮЖЕТ:
#   1. ITEMS            — какие бывают предметы;
#   2. TRIGGERS         — что и как реагирует;
#   3. CHAPTER_LOADOUT  — что есть у игрока при переходе из меню «Перейти к»;
#   4. лейблы-реакции   — диалоги, которые играют триггеры.
#
# Примеры ниже — шаблоны. Тексты реакций с пометкой «(пример)» замените своими.
# ---------------------------------------------------------------------------


# 1. ПРЕДМЕТЫ --------------------------------------------------------------
# id (латиница, не менять после релиза!) -> описание.
# icon — необязательно: путь к картинке, покажется в дневнике.
define ITEMS = {
    "door_key": {"name": "Ключ от двери", "desc": "Ключ от какой-то двери."},
    "old_map":  {"name": "Старая карта",  "desc": "Потёртая карта."},
    "photo":    {"name": "Фотография",    "desc": "Выцветший снимок."},
    # "amulet": {"name": "Амулет", "desc": "...", "icon": "images/items/amulet.png"},
}


# 2. ТРИГГЕРЫ --------------------------------------------------------------
# Trigger(id, event=..., arg=..., when=..., label=..., do=..., once=True)
#   id     — уникальный и неизменный (по нему помнится «уже сработал»)
#   event  — item_added / item_removed / item_used / flag_set / checkpoint /
#            chapter_start / chapter_end
#   arg    — какой именно предмет/флаг/точка/глава (строка или список)
#   when   — доп. условие: lambda: has_item("x") and has_flag("y")
#            (если нет event — «триггер-состояние», см. core/triggers.rpy)
#   label  — лейбл с диалогом (должен заканчиваться return)
#   do     — python-функция, выполняется сразу: lambda: renpy.notify("...")
define TRIGGERS = [

    # Нашли ключ -> реплика героя.
    Trigger("t_door_key", event="item_added", arg="door_key",
            label="react_door_key"),

    # Дошли до точки сюжета -> короткое уведомление, без диалога.
    Trigger("t_spirit_brought", event="checkpoint", arg="spirit_brought",
            do=lambda: renpy.notify("Дневник обновлён")),

    # Собрали ОБА предмета (в любом порядке) -> реакция один раз.
    Trigger("t_map_and_photo",
            when=lambda: has_item("old_map") and has_item("photo"),
            label="react_map_and_photo"),

    # Шаблон: реакция на выбор в меню (флаг ставится в script.rpy, глава 3).
    # Trigger("t_ante_agreed", event="flag_set", arg="ante_agreed",
    #         label="react_ante_agreed"),
]


# 3. «ПЕРЕЙТИ К» -------------------------------------------------------------
# Если игрок прыгает в главу из меню, у него пустой инвентарь. Здесь описано,
# что должно быть на старте главы. Если главы тут нет — ничего не меняем.
#   items — предметы; flags — флаги; checkpoints — пройденные точки;
#   fired — id триггеров, которые к этому моменту уже должны были сработать.
define CHAPTER_LOADOUT = {
    # "chapter_4": {
    #     "items": ["door_key"],
    #     "flags": ["ante_agreed"],
    #     "checkpoints": ["spirit_brought"],
    #     "fired": ["t_door_key", "t_spirit_brought"],
    # },
}


# 4. РЕАКЦИИ ----------------------------------------------------------------
# Внутри доступны: trigger_ctx["event"], trigger_ctx["arg"].
label react_door_key:
    p "(пример) Ключ… Наверняка подойдёт к чему-то в этом доме."
    return

label react_map_and_photo:
    p "(пример) Карта и фотография — похоже, это части одной истории."
    return

# label react_ante_agreed:
#     "Анте кивает."
#     return
