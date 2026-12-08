# game/core/items.rpy
# ---------------------------------------------------------------------------
# API ДЛЯ СКРИПТА: предметы, флаги, контрольные точки.
#
#   $ give_item("door_key")          # положить предмет  (событие item_added)
#   $ remove_item("door_key")        # забрать предмет   (событие item_removed)
#   $ use_item("door_key")           # «использовал»     (событие item_used)
#   if has_item("door_key"):         # проверка в сценарии
#   $ set_flag("ante_agreed")        # поставить флаг    (событие flag_set)
#   if has_flag("ante_agreed"):
#   $ checkpoint("ritual_circle")    # сюжетная точка    (событие checkpoint)
#
# Каталог предметов (ITEMS) лежит в game/story_content.rpy.
#
# ВАЖНО: все эти функции могут запустить реакцию-лейбл (диалог). Поэтому
#  * вызывайте их отдельной строкой `$ ...`, а не внутри условий;
#  * не оборачивайте вызов в `try/except Exception` — так вы проглотите
#    служебное исключение, которым Ren'Py уходит в лейбл реакции.
# ---------------------------------------------------------------------------

init -6 python:

    def _esc(text):
        """Экранирование для renpy.notify (там [ и { — спецсимволы)."""
        return text.replace("[", "[[").replace("{", "{{")

    def item_info(item_id):
        return ITEMS.get(item_id, {"name": item_id, "desc": ""})

    def _check_item(item_id):
        if item_id not in ITEMS and config.developer:
            raise Exception("Неизвестный предмет: %r. Добавьте его в ITEMS "
                            "(game/story_content.rpy)." % (item_id,))

    # ---- предметы ----------------------------------------------------------
    def has_item(item_id):
        return item_id in store.inventory

    def has_all_items(*item_ids):
        return all(i in store.inventory for i in item_ids)

    def has_any_item(*item_ids):
        return any(i in store.inventory for i in item_ids)

    def give_item(item_id, silent=False):
        _check_item(item_id)
        if item_id in store.inventory:
            return False
        store.inventory.append(item_id)
        if not silent:
            renpy.notify("Получено: " + _esc(item_info(item_id)["name"]))
        fire_event("item_added", item_id)       # может уйти в реакцию
        return True

    def remove_item(item_id, silent=True):
        if item_id not in store.inventory:
            return False
        store.inventory.remove(item_id)
        if not silent:
            renpy.notify("Потеряно: " + _esc(item_info(item_id)["name"]))
        fire_event("item_removed", item_id)
        return True

    def use_item(item_id):
        if item_id not in store.inventory:
            return False
        fire_event("item_used", item_id)
        return True

    # ---- флаги -------------------------------------------------------------
    def has_flag(name):
        return name in store.story_flags

    def set_flag(name):
        if name in store.story_flags:
            return False
        store.story_flags.add(name)
        fire_event("flag_set", name)
        return True

    def clear_flag(name):
        store.story_flags.discard(name)

    # ---- контрольные точки -------------------------------------------------
    def checkpoint(name):
        """Отметить, что игрок дошёл до момента. Триггер на точку по умолчанию
        срабатывает один раз, даже если сцену пройдут повторно."""
        store.checkpoints_seen.add(name)
        fire_event("checkpoint", name)

    def reached(name):
        return name in store.checkpoints_seen

# Для кнопок/хотспотов в экранах: action Call("pickup", "door_key")
# (renpy.call из экранного Function надёжно не работает, Call — работает).
label pickup(item_id):
    $ give_item(item_id)
    return
