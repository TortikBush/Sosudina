# game/screens/game_menu/diary_items.rpy   (НОВЫЙ файл)
# Вкладка «Предметы» в дневнике: показывает то, что лежит в инвентаре.
# Подстройте xpos/ypos/size под свой макет (в дневнике они у вас подгоняются
# вручную, поэтому значения здесь ориентировочные).

screen diary_items_tab():

    viewport:
        xpos 160
        ypos 220
        xysize (2400, 1500)
        mousewheel True
        draggable True

        vbox:
            spacing 40

            if not inventory:
                text "Пока пусто":
                    size 52
                    color "#ffdd80"

            for item_id in inventory:
                $ info = item_info(item_id)

                hbox:
                    spacing 40

                    if info.get("icon"):
                        add Transform(info["icon"], size=(220, 220))

                    vbox:
                        spacing 10

                        text info["name"]:
                            size 60
                            color "#ffdd80"

                        text info.get("desc", ""):
                            size 38
                            color "#ffffff"
                            xmaximum 1800
