# game/screens/game_menu/diary.rpy

default persistent.diary_chapters = []
default diary_tab = "notes"  # notes, messages, items

default diary_date = "8158 г. 12.09 16:00"
default diary_location = "Лес, поле"
default diary_characters = ["Тот над кем провели ритуал", "Тот кто провел ритуал", "Человек в шляпе", "Неизвестный силуэт"]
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
    "Сообщение 3: Встретимся завтра."
]

default diary_items = [
    "Ключ от двери",
    "Старая карта",
    "Фотография"
]


screen diary():
    

        tag menu

        add "gui/overlay/Font_dnevnik.png"
    
  

        vbox:
            xalign 0.5
            spacing 30

            hbox:
                xalign 0.5
                spacing 50 
                xoffset -1040
                yoffset 50   
            # Кнопки-вкладки
                button:
                    xsize 520
                    ysize 90
                    style "tab_button"
                    background Transform(
                            "images/Vkadka_activ.png" if diary_tab == "notes" else "images/Vkladka_passiv.png",
                            size=(520, 90)
                        )
                    
                    action SetVariable("diary_tab", "notes")
                    $ text_style = "tab_button_text_active" if diary_tab == "notes" else "tab_button_text"
                    
                    text "Дневник":
                        style text_style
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
                    $ text_style = "tab_button_text_active" if diary_tab == "messages" else "tab_button_text"
                    text "Сообщения":
                        style text_style
                        xalign 0.5
                        yalign 0.5
                       
                
                # Предметы
                button:
                    xsize 520
                    ysize 90
                    style "tab_button"
                    background Transform(
                            "images/Vkadka_activ.png" if diary_tab == "items" else "images/Vkladka_passiv.png",
                              size=(520, 90)
                        )
                    
                    
                    action SetVariable("diary_tab", "items")
                    $ text_style = "tab_button_text_active" if diary_tab == "items" else "tab_button_text"

                    text "Предметы":
                        style text_style
                        xalign 0.5
                        yalign 0.5
                        
                    
                null height 20
            
# Содержимое вкладок
            # Содержимое вкладок
            if diary_tab == "notes":
       
                hbox:
                    spacing 80
                    xpos 120
                    ypos 180

                    # Список глав
                    vbox:
                        spacing 100

                        $ persistent.diary_chapters = ["chapter_1"]

                        for chapter in persistent.diary_chapters:

                            textbutton chapter_names.get(chapter, chapter):
                                text_size 45
                                text_color "#ffffff"
                                action SetVariable("current_chapter", chapter)

                    # Текст главы
                    frame:
                        background None
                        xsize 1200
                        ysize 800

                        text chapter_texts.get(current_chapter, ""):
                            size 40
                            color "#ffffff"
                            font "fronts/NEOTHIC1.ttf"
                            xalign 0.0
                            yalign 0.0

            elif diary_tab == "messages":

                pass

            elif diary_tab == "items":

                pass

        null height 30

        textbutton "Закрыть":
            text_size 40
            action Return()