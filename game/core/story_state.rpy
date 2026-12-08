# game/core/story_state.rpy
# ---------------------------------------------------------------------------
# СОХРАНЯЕМОЕ СОСТОЯНИЕ СЮЖЕТА
#
# Всё здесь — обычные переменные (default). Они:
#   * попадают в файл сохранения;
#   * откатываются стрелкой rollback;
#   * НЕ лежат в persistent (persistent общий для всех сохранений).
#
# Новые `default` безопасны для старых сохранений: при загрузке Ren'Py сам
# создаёт недостающие переменные со значениями по умолчанию.
# ---------------------------------------------------------------------------

default inventory = []                  # id предметов в порядке получения
default story_flags = set()             # флаги сюжета: "ante_agreed", ...
default checkpoints_seen = set()        # пройденные контрольные точки
default fired_triggers = set()          # id триггеров, которые уже сработали

default event_queue = []                # служебное: очередь событий
default trigger_queue = []              # служебное: реакции-лейблы в ожидании
default trigger_busy = False            # служебное: сейчас играет реакция
default trigger_ctx = {}                # что вызвало текущую реакцию

default story_chapter = ""              # глава, в которой игрок сейчас
default story_next_chapter = "chapter_1"  # какую главу ждём следующей
default save_version = 1                # 1 = сохранения до системы триггеров

define SAVE_VERSION = 2                 # поднимайте, когда меняете формат


init -8 python:

    def migrate_save():
        """Вызывается при каждой загрузке. Должна быть безопасной и
        идемпотентной: её можно выполнять сколько угодно раз."""

        # Предметов, которых больше нет в каталоге ITEMS, быть не должно
        # (иначе дневник упадёт на неизвестном id).
        store.inventory[:] = [i for i in store.inventory if i in ITEMS]

        # Сюда добавляйте шаги миграции при будущих изменениях:
        # if store.save_version < 3:
        #     ...перенести данные...

        if store.save_version < SAVE_VERSION:
            store.save_version = SAVE_VERSION


# Специальный лейбл Ren'Py: вызывается после загрузки любого сохранения.
label after_load:
    $ migrate_save()
    return
