# game/script.rpy   (ЗАМЕНЯЕТ старый файл)
# Реплики и порядок событий не менялись. Изменено только «обвязка» глав:
# вместо 4–5 одинаковых строк в начале каждой главы — begin_chapter(),
# вместо `complete_chapter` + `jump chapter_N+1` — finish_chapter() +
# jump expression next_chapter_label().

# Устаревшие переменные: сейчас нигде не используются, но оставлены, чтобы
# старые сохранения, где они есть, грузились без сюрпризов.
default return_to_main_menu = False
default started_from_chapter_menu = False

# Выбранная вкладка главы в дневнике (экран diary). Не путать с
# persistent.current_chapter и store.story_chapter (в какой главе игрок).
default current_chapter = ""

# Персонажи
define p = Character("Пифон", color="#c8c8ff", window_style = "right_window")
define L = Character("Ламия", color="#ff635e", window_style = "left_window",namebox_style="left_namebox")

# Изображения таро
image lami = "lami_taro.png"
image exi = "exi_taro.png"
image pifi = "pifon_taro.png"
image Lami_def = "Lami_def.png"


# Начало игры
label start:
    $ persistent.diary_player_notes = {}
    $ renpy.save_persistent()
    $ config.rollback_enabled = True
    $ renpy.show_screen("quick_menu")
    $ story_next_chapter = "chapter_1"

    scene livingroom

    show pifon_book at left

    p "Что значит нет продолжения?"

    show Lami_def at right

    L "Ну вот так, я не смогла следующую книгу найти"

    L "Скорее всего при переезде забыли"

    show pifon_book at left

    p "И как я узнаю кто убийца?"

    show Lami_def at right

    L "Можешь использовать свои видения"

    show pifon_book at left

    p "Очень смешно"

    jump chapter_1


# Глава 1: Анте приносит пойманный дух
label chapter_1:
    $ begin_chapter("chapter_1")

    scene bg_forest
    "Анте приносит пойманный дух..."
    "я ебу бабу ягу"

    # ПРИМЕР работы триггеров (удалите, когда проверите):
    $ give_item("door_key")             # -> уведомление + реакция react_door_key
    $ checkpoint("spirit_brought")      # -> уведомление «Дневник обновлён»

    $ finish_chapter("chapter_1")
    jump expression next_chapter_label("chapter_1")


# Глава 2: Ритуал
label chapter_2:
    $ begin_chapter("chapter_2")

    scene bg_temple
    "Ритуал начинается..."

    $ finish_chapter("chapter_2")
    jump expression next_chapter_label("chapter_2")


# Глава 3: разговор Анте и Пифона
label chapter_3:
    $ begin_chapter("chapter_3")

    scene bg_clearing

    menu:
        "Что скажешь?"
        "Да":
            $ set_flag("ante_agreed")
            "Анте соглашается."
        "Нет":
            $ set_flag("ante_refused")
            "Анте отказывается."

    $ finish_chapter("chapter_3")
    jump expression next_chapter_label("chapter_3")


# Глава 4: видение
label chapter_4:
    $ begin_chapter("chapter_4")

    scene bg_vision
    "Пифон видит странное видение..."

    $ finish_chapter("chapter_4")
    jump expression next_chapter_label("chapter_4")


# Глава 5: интерактив
label chapter_5:
    $ begin_chapter("chapter_5")

    "интерактив..."

    $ finish_chapter("chapter_5")
    jump expression next_chapter_label("chapter_5")


# Глава 6: Ехидна приносит письмо
label chapter_6:
    $ begin_chapter("chapter_6")

    "Ехидна приносит письмо..."

    $ finish_chapter("chapter_6")
    jump expression next_chapter_label("chapter_6")


# Глава 7: поездка
label chapter_7:
    $ begin_chapter("chapter_7")

    "поездка..."

    $ finish_chapter("chapter_7")
    jump expression next_chapter_label("chapter_7")


# Глава 8: разговор Пифона и Ламии
label chapter_8:
    $ begin_chapter("chapter_8")

    "разговор Пифона и Ламии..."

    $ finish_chapter("chapter_8")
    jump expression next_chapter_label("chapter_8")     # -> end_game


label end_game:
    "Конец игры"
    $ renpy.full_restart()
    return
