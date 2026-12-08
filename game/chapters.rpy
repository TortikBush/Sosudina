# game/chapters.rpy   (ЗАМЕНЯЕТ старый файл)
# ---------------------------------------------------------------------------
# РЕЕСТР ГЛАВ + начало/конец главы.
#
# Раньше названия глав дублировались в persistent.chapter_progress, а каждая
# глава в script.rpy копировала 4–5 одинаковых строк. Теперь:
#   * список глав и их названия — ОДИН раз, ниже в CHAPTERS;
#   * в persistent лежат только флаги unlocked/completed (общие для игры);
#   * в script.rpy глава начинается begin_chapter(...), заканчивается
#     finish_chapter(...).
# Метки chapter_1…chapter_8 не переименованы — на них смотрят старые
# сохранения и кнопка «Перейти к».
# ---------------------------------------------------------------------------

init -5 python:

    CHAPTERS = [
        # diary=True — глава появляется в дневнике, когда игрок до неё дошёл
        # (в дневнике сейчас заготовки только под главы 1–3).
        # announce — текст уведомления при старте главы (необязательно).
        {"id": "chapter_1", "title": "Анте приносит пойманный дух", "diary": True, "announce": "CHAPTER 1 STARTED"},
        {"id": "chapter_2", "title": "Ритуал", "diary": True},
        {"id": "chapter_3", "title": "разговор Анте и Пифона", "diary": True},
        {"id": "chapter_4", "title": "видение"},
        {"id": "chapter_5", "title": "интерактив"},
        {"id": "chapter_6", "title": "Ехидна приносит письмо"},
        {"id": "chapter_7", "title": "поездка"},
        {"id": "chapter_8", "title": "разговор Пифона и Ламии"},
    ]

    CHAPTER_ORDER = [c["id"] for c in CHAPTERS]
    CHAPTER_BY_ID = dict((c["id"], c) for c in CHAPTERS)

    # ---- справочные функции (без побочных эффектов, годятся для экранов) ---
    def chapter_title(chapter_id):
        return CHAPTER_BY_ID[chapter_id]["title"]

    def chapter_flags(chapter_id):
        """Только чтение: {'unlocked': bool, 'completed': bool}."""
        return persistent.chapter_progress.get(
            chapter_id, {"unlocked": False, "completed": False})

    def next_chapter_id(chapter_id):
        i = CHAPTER_ORDER.index(chapter_id)
        return CHAPTER_ORDER[i + 1] if i + 1 < len(CHAPTER_ORDER) else None

    def next_chapter_label(chapter_id):
        """Куда прыгать после главы: следующая глава или end_game."""
        return next_chapter_id(chapter_id) or "end_game"

    # ---- запись в persistent ----------------------------------------------
    def chapter_state(chapter_id):
        """Для записи: создаёт запись, если её ещё нет (новые главы,
        старый persistent)."""
        d = persistent.chapter_progress
        if chapter_id not in d:
            d[chapter_id] = {"unlocked": False, "completed": False}
        return d[chapter_id]

    def unlock_diary_chapter(chapter_id):
        if chapter_id not in persistent.diary_chapters:
            persistent.diary_chapters.append(chapter_id)
        renpy.save_persistent()

    # ---- «перейти к»: что должно быть у игрока на старте главы --------------
    def apply_chapter_loadout(chapter_id):
        """Если в главу попали НЕ по порядку (меню «Перейти к»), приводим
        инвентарь/флаги к тому, что обычно есть к этому моменту.
        Описывается в CHAPTER_LOADOUT (game/story_content.rpy)."""
        lo = CHAPTER_LOADOUT.get(chapter_id)
        if lo is None:
            return                      # для главы ничего не задано — не трогаем
        store.inventory[:] = [i for i in lo.get("items", []) if i in ITEMS]
        store.story_flags.clear()
        store.story_flags.update(lo.get("flags", []))
        store.checkpoints_seen.clear()
        store.checkpoints_seen.update(lo.get("checkpoints", []))
        store.fired_triggers.clear()
        store.fired_triggers.update(lo.get("fired", []))

    # ---- начало и конец главы ---------------------------------------------
    def begin_chapter(chapter_id):
        data = CHAPTER_BY_ID[chapter_id]

        # Пришли не из предыдущей главы (меню «Перейти к») — выдаём «набор».
        if store.story_next_chapter != chapter_id:
            apply_chapter_loadout(chapter_id)

        store.story_chapter = chapter_id
        store.story_next_chapter = chapter_id
        store.save_version = SAVE_VERSION

        chapter_state(chapter_id)["unlocked"] = True
        persistent.current_chapter = chapter_id
        if data.get("diary"):
            unlock_diary_chapter(chapter_id)        # внутри save_persistent
        else:
            renpy.save_persistent()

        # то, что раньше копировалось в начало каждой главы
        config.rollback_enabled = True
        store.quick_menu_open = False
        renpy.show_screen("quick_menu")
        if data.get("announce"):
            renpy.notify(data["announce"])

        fire_event("chapter_start", chapter_id)     # может уйти в реакцию

    def finish_chapter(chapter_id):
        chapter_state(chapter_id)["completed"] = True
        nxt = next_chapter_id(chapter_id)
        if nxt:
            chapter_state(nxt)["unlocked"] = True
        store.story_next_chapter = nxt or ""
        renpy.save_persistent()
        fire_event("chapter_end", chapter_id)       # может уйти в реакцию

    # старое имя оставлено, чтобы не сломать чужие вызовы
    def complete_chapter(chapter_id):
        finish_chapter(chapter_id)


# Не хранит названия, только флаги. Для уже существующего persistent
# значение не меняется (default срабатывает только если переменной нет).
default persistent.chapter_progress = {}
default persistent.diary_chapters = []
default persistent.current_chapter = "chapter_1"
