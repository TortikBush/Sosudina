# game/core/triggers.rpy
# ---------------------------------------------------------------------------
# ДВИЖОК ТРИГГЕРОВ. Здесь менять ничего не нужно — свои триггеры вы пишете
# в game/story_content.rpy.
#
# Как это работает:
#   1. Любое действие (give_item, set_flag, checkpoint, начало/конец главы)
#      вызывает fire_event(событие, аргумент).
#   2. Движок проходит по списку TRIGGERS и выбирает подходящие.
#   3. У подходящего триггера:
#        do=...     — python-функция выполняется сразу (уведомление, флаг…);
#        label=...  — лейбл с диалогом ставится в очередь и проигрывается
#                     сразу после текущей строки скрипта.
#   4. «Уже сработал» хранится в fired_triggers — это переменная СОХРАНЕНИЯ,
#      поэтому после загрузки/отката триггер не сработает повторно и не
#      потеряется.
#
# События: item_added, item_removed, item_used, flag_set, checkpoint,
#          chapter_start, chapter_end.
# Триггер без event, но с when=... — «состояние»: проверяется после каждого
# события и срабатывает один раз, когда условие стало истинным
# (например, «собраны все части амулета»).
# ---------------------------------------------------------------------------

init -4 python:

    class Trigger(object):
        def __init__(self, id, event=None, arg=None, when=None,
                     label=None, do=None, once=True):
            if event is None and when is None:
                raise Exception("Trigger %r: нужен event или when" % (id,))
            self.id = id                # уникальный и СТАБИЛЬНЫЙ id
            self.event = event
            self.arg = arg              # строка или список/кортеж строк
            self.when = when            # функция без аргументов -> bool
            self.label = label
            self.do = do
            # триггеры-состояния всегда одноразовые, иначе они бы
            # срабатывали после каждого события
            self.once = True if event is None else once

    def _arg_matches(wanted, arg):
        if wanted is None:
            return True
        if isinstance(wanted, str):
            return wanted == arg
        return arg in wanted

    def _trigger_applies(t, event, arg):
        if t.event is not None:
            if t.event != event or not _arg_matches(t.arg, arg):
                return False
        if t.once and t.id in store.fired_triggers:
            return False
        if t.when is not None and not t.when():
            return False
        return True

    def fire_event(event, arg=None):
        store.event_queue.append((event, arg))

        # Если мы уже внутри обработки (do-функция выдала предмет и т.п.) —
        # событие просто встало в очередь, внешний цикл его разберёт.
        if fire_event.running:
            return
        fire_event.running = True
        try:
            while store.event_queue:
                ev, a = store.event_queue.pop(0)
                for t in TRIGGERS:
                    if not _trigger_applies(t, ev, a):
                        continue
                    if t.once:
                        store.fired_triggers.add(t.id)
                    if t.do is not None:
                        t.do()
                    if t.label is not None:
                        store.trigger_queue.append((t.label, ev, a))
        finally:
            fire_event.running = False

        # Реакции-диалоги играем только когда мы НЕ внутри другой реакции.
        if store.trigger_queue and not store.trigger_busy:
            renpy.call("trigger_dispatch")

    fire_event.running = False


# Проигрывает очередь реакций. Реакция-лейбл обязана заканчиваться `return`.
label trigger_dispatch:
    $ trigger_busy = True
    while trigger_queue:
        $ trg_label, trg_event, trg_arg = trigger_queue.pop(0)
        $ trigger_ctx = {"event": trg_event, "arg": trg_arg}
        if renpy.has_label(trg_label):
            call expression trg_label
        elif config.developer:
            $ renpy.error("Триггер ссылается на несуществующий лейбл: " + trg_label)
    $ trigger_busy = False
    return
