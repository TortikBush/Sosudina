


default return_to_main_menu = False
default started_from_chapter_menu = False

default current_chapter = ""
# default started_from_chapter_menu = False
# Персонажи
define p = Character("Пифон", color="#c8c8ff", window_style = "right_window")
define L = Character("Ламия", color="#ff635e", window_style = "left_window",namebox_style="left_namebox")




# Изображения таро 
image lami = "lami_taro.png"
image exi = "exi_taro.png"
image pifi = "pifon_taro.png"
image Lami_def = "Lami_def.png"

# label continue_game:
#     $ chapter = persistent.start_from_chapter
#     $ persistent.start_from_chapter = ""
#     jump expression chapter

# Начало игры

label start:
    $ persistent.diary_player_notes = {}
    $ renpy.save_persistent()
    $ config.rollback_enabled = True
    $ renpy.show_screen("quick_menu")

    if return_to_main_menu:
        $ return_to_main_menu = False
        $ renpy.call_in_new_context("_main_menu")
        return



    scene livingroom
    # $ config.rollback_enabled = False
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
    $ unlock_diary_chapter("chapter_1") 
    $ renpy.show_screen("quick_menu")
    $ config.rollback_enabled = True
    $ renpy.notify("CHAPTER 1 STARTED")
    $ persistent.chapter_progress["chapter_1"]["unlocked"] = True
    $ renpy.save_persistent()
    $ persistent.current_chapter = "chapter_1"

    scene bg_forest
    "Анте приносит пойманный дух..."
    "я ебу бабу ягу"
    
    $ complete_chapter("chapter_1")
    
    jump chapter_2

# Глава 2: Ритуал
label chapter_2:
    $ renpy.show_screen("quick_menu")
    $ config.rollback_enabled = True
    $ quick_menu_open = False

    scene bg_temple
    "Ритуал начинается..."
    
    $ complete_chapter("chapter_2")
    jump chapter_3

# Глава 3: разговор Анте и Пифона
label chapter_3:
    $ config.rollback_enabled = True
    $ renpy.show_screen("quick_menu")
    $ quick_menu_open = False
  
    scene bg_clearing
    
    menu:
        "Что скажешь?"
        "Да":
            "Анте соглашается."
        "Нет":
            "Анте отказывается."
    
    $ complete_chapter("chapter_3")
    jump chapter_4


# Глава 4: видение
label chapter_4:
    $ config.rollback_enabled = True
    $ renpy.show_screen("quick_menu")
    $ quick_menu_open = False
   
    scene bg_vision
    "Пифон видит странное видение..."
    
    $ complete_chapter("chapter_4")
    jump chapter_5

# Глава 5: интерактив
label chapter_5:
    $ config.rollback_enabled = True
    $ renpy.show_screen("quick_menu")
    $ quick_menu_open = False

    "интерактив..."
    
    $ complete_chapter("chapter_5")
    jump chapter_6

# Глава 6: Ехидна приносит письмо
label chapter_6:
    $ config.rollback_enabled = True
    $ renpy.show_screen("quick_menu")
    $ quick_menu_open = False
  
    "Ехидна приносит письмо..."
    
    $ complete_chapter("chapter_6")
    jump chapter_7

# Глава 7: поездка
label chapter_7:
    $ config.rollback_enabled = True
    $ renpy.show_screen("quick_menu")
    $ quick_menu_open = False
   
    "поездка..."
    
    $ complete_chapter("chapter_7")
    jump chapter_8

# Глава 8: разговор Пифона и Ламии
# label chapter_8:
#     $ config.rollback_enabled = True
#     $ quick_menu_open = False
#     $ renpy.show_screen("quick_menu")
#     "разговор Пифона и Ламии..."
    
#     $ complete_chapter("chapter_8")
#     if started_from_chapter_menu:
#         python:
#             started_from_chapter_menu = False
#             return_to_main_menu = True
#         return  
#     else:
#         jump end_game
label chapter_8:
    $ config.rollback_enabled = True
    $ renpy.show_screen("quick_menu")
    "разговор Пифона и Ламии..."
    
    $ complete_chapter("chapter_8")
    if store.started_from_chapter_menu:
        $ store.started_from_chapter_menu = False
        $ store.return_to_main_menu = True
        return
label end_game:
    "Конец игры"
    $ renpy.full_restart()
    return