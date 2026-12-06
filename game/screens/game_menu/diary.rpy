# # game/screens/game_menu/diary.rpy
init python:
    from datetime import datetime as diary_datetime

default persistent.diary_player_notes = {}
default persistent.diary_chapters = []
default diary_tab = "notes"  # notes, messages, items

default diary_date = "8158 г. 12.09 16:00"
default diary_location = "Лес, поле"
default diary_characters = [
    "Тот над кем провели ритуал",
    "Тот кто провел ритуал",
    "Человек в шляпе",
    "Неизвестный силуэт",
]
default diary_note = "Текст заметки"

default chapter_names = {
    "chapter_1": "Глава 1. Ритуал",
    "chapter_2": "Глава 2. Пробуждение",
    "chapter_3": "Глава 3. Побег",
}

default chapter_texts = {
    "chapter_1": "Здесь будет текст первой главы.",
    "chapter_2": "Здесь будет текст второй главы.",
    "chapter_3": "Здесь будет текст третьей главы.",
}

default diary_messages = [
    "Сообщение 1: Привет!",
    "Сообщение 2: Как дела?",
    "Сообщение 3: Встретимся завтра.",
]

default diary_items = [
    "Ключ от двери",
    "Старая карта",
    "Фотография",
]


screen diary():
    tag menu

    default editing_note = None
    default note_draft = ""

    add "gui/overlay/Font_dnevnik.png"

    vbox:
        xalign 0.5
        spacing 30

        # Кнопки-вкладки
        hbox:
            xalign 0.5
            spacing 50
            xoffset -1040
            yoffset 50

            button:
                xsize 520
                ysize 90
                style "tab_button"
                background Transform(
                    "images/Vkadka_activ.png" if diary_tab == "notes" else "images/Vkladka_passiv.png",
                    size=(520, 90)
                )
                action SetVariable("diary_tab", "notes")

                text "Дневник":
                    style ("tab_button_text_active" if diary_tab == "notes" else "tab_button_text")
                    xalign 0.5
                    yalign 0.5

            button:
                xsize 520
                ysize 90
                style "tab_button"
                background Transform(
                    "images/Vkadka_activ.png" if diary_tab == "messages" else "images/Vkladka_passiv.png",
                    size=(520, 90)
                )
                action SetVariable("diary_tab", "messages")

                text "Сообщения":
                    style ("tab_button_text_active" if diary_tab == "messages" else "tab_button_text")
                    xalign 0.5
                    yalign 0.5

            button:
                xsize 520
                ysize 90
                style "tab_button"
                background Transform(
                    "images/Vkadka_activ.png" if diary_tab == "items" else "images/Vkladka_passiv.png",
                    size=(520, 90)
                )
                action SetVariable("diary_tab", "items")

                text "Предметы":
                    style ("tab_button_text_active" if diary_tab == "items" else "tab_button_text")
                    xalign 0.5
                    yalign 0.5

            null height 20

        # Содержимое вкладок
        if diary_tab == "notes":
            hbox:
                spacing 80
                xpos 120
                ypos 180

                # Список глав
                vbox:
                    spacing 100

                    $ unlocked_chapters = persistent.diary_chapters
                    $ visible_chapters = ["chapter_1"] + [c for c in unlocked_chapters if c != "chapter_1"]

                    for chapter in visible_chapters:
                        if chapter == "chapter_1":
                            $ is_active = chapter in unlocked_chapters and current_chapter == chapter

                            button:
                                style "tab_button"
                                padding (0, 0)
                                xysize (450, 180)
                                xoffset -1115
                                yoffset -60
                                action SetVariable("current_chapter", chapter)
                                sensitive (chapter in unlocked_chapters)

                                fixed:
                                    xysize (450, 180)

                                    add Transform(
                                        "gui/tab_active.png" if is_active else "gui/tab_idle.png",
                                        size=(450, 180)
                                    )

                                    text "Глава 1":
                                        style ("tab_button_text_active" if is_active else "tab_button_text")
                                        xalign 0.5
                                        yalign 0.5

                        else:
                            textbutton chapter_names.get(chapter, chapter):
                                xoffset -1000
                                yoffset -60
                                text_size 45
                                text_color "#ffdd80"
                                text_insensitive_color "#0a7a72"
                                action SetVariable("current_chapter", chapter)
                                sensitive (chapter in unlocked_chapters)

                # Постоянное место под правую панель.
                fixed:
                    xysize (1200, 800)

                    if current_chapter == "chapter_1" and "chapter_1" in unlocked_chapters:
                        viewport:
                            xysize (2000, 2050)
                            xoffset -900
                            yoffset 0
                            mousewheel True

                            vbox:
                                xsize 2050

                                null height 20

                                for note_key in ("chapter_1_people", "chapter_1_location"):
                                    $ is_people = note_key == "chapter_1_people"
                                    $ note_text = persistent.diary_player_notes.get(note_key, "")

                                    vbox:
                                        spacing 10
                                        # xsize (1500 if is_people else 1460)
                                        xsize 2050
                                        xoffset 0

                                        if is_people:
                                            text "Действующие лица ритуала:":
                                                size 100
                                                color "#ffdd80"

                                            for person in diary_characters:
                                                text ("- " + person):
                                                    size 40
                                                    color "#ffdd80"

                                        else:
                                            text ("Локация: " + diary_location):
                                                size 52
                                                color "#ffdd80"

                                        # Одинаковая разметка для обеих заметок.
                                        vbox:
                                            xsize 2000
                                            spacing 8

                                            fixed:
                                                xysize (2000, 320)

                                                add Transform(
                                                    "gui/overlay/note.png",
                                                    size=(2000, 320)
                                                )

                                                viewport:
                                                    xpos 24
                                                    ypos 116
                                                    xysize (1952, 184)
                                                    mousewheel "change"

                                                    vbox:
                                                        xsize 1952

                                                        if editing_note == note_key:
                                                            input:
                                                                value ScreenVariableInputValue("note_draft")
                                                                length 540
                                                                multiline True
                                                                xmaximum 1952
                                                                language "anywhere"
                                                                layout "greedy"

                                                                size 32
                                                                color "#ffdd80"
                                                                action NullAction()
                                                        else:
                                                            text (note_text.replace("{", "{{") if note_text else diary_note):
                                                                substitute False
                                                                xmaximum 1952
                                                                language "anywhere"
                                                                layout "greedy"
                                                                size 32
                                                                color "#e36b6d"

                                                # Прозрачная кнопка у правого края плашки.
                                                if editing_note != note_key:
                                                    button:
                                                        xalign 1.0
                                                        ypos 0
                                                        xysize (110, 82)
                                                        padding (0, 0)
                                                        background None
                                                        hover_background None
                                                        focus_mask None
                                                        action [
                                                            SetScreenVariable("note_draft", note_text),
                                                            SetScreenVariable("editing_note", note_key)
                                                        ]

                                                        null

                                            # Этот ряд занимает место даже вне редактирования:
                                            # «Локация» не сдвигается при открытии редактора.
                                            fixed:
                                                xysize (1400, 48)

                                                if editing_note == note_key:
                                                    hbox:
                                                        xpos 24
                                                        yalign 0.5
                                                        spacing 32

                                                        textbutton "Сохранить":
                                                            padding (0, 0)
                                                            text_size 26
                                                            action [
                                                                SetDict(persistent.diary_player_notes, note_key, note_draft),
                                                                Function(renpy.save_persistent),
                                                                SetScreenVariable("editing_note", None)
                                                            ]

                                                        textbutton "Отмена":
                                                            padding (0, 0)
                                                            text_size 26
                                                            action SetScreenVariable("editing_note", None)

                                    if is_people:
                                        null height 24

                    elif current_chapter != "chapter_1":
                        frame:
                            background None
                            xysize (1200, 800)

                            text chapter_texts.get(current_chapter, ""):
                                size 40
                                color "#ffffff"
                                font "fronts/NEOTHIC1.ttf"

        elif diary_tab == "messages":
            pass

        elif diary_tab == "items":
            pass

    null height 30
        # Игровая дата и время в правом верхнем углу.
       # Местная дата и время на устройстве игрока.
    if diary_tab == "notes":
        $ diary_now = diary_datetime.now()
        $ diary_year = diary_now.strftime("%Y") + " г"
        $ diary_day_month = diary_now.strftime("%d.%m")
        $ diary_time = diary_now.strftime("%H:%M")

        timer 1.0 action Function(renpy.restart_interaction, _update_screens=False) repeat True

        vbox:
            xalign 0.985
            xoffset -100
            ypos 0.09
            spacing 30

            text diary_year:
                xalign 0.5
                xoffset 100
                yoffset 0
                size 130
                color "#ffdd80"

            hbox:
                xalign 0.5
                spacing 60

                text diary_day_month:
                    yalign 0.5
                    xoffset 50
                    size 80
                    color "#4e888b"

                text diary_time:
                    yalign 0.5
                    xoffset 50
                    size 55
                    color "#4e888b"



    textbutton "Закрыть":
        text_size 40
        action Return()
