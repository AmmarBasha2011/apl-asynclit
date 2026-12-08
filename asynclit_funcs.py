"""مولّد تلقائياً — مكتبة asynclit لـ APL.

مكتبة asynclit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asynclit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNCLIT_FUNCS = {
    "اسينكليت_إعادة_محاولة_إعادة_محاولة_بوليسي": "asynclit.retry.RetryPolicy",
    "اسينكليت_إعادة_محاولة_إعادة_محاولة_بوليسي_بدء_وقت": "asynclit.retry.RetryPolicy.start_time",
    "اسينكليت_إعادة_محاولة_إعادة_محاولة_بوليسي_تأخير_فور_محاولة": "asynclit.retry.RetryPolicy.delay_for_attempt",
    "اسينكليت_إعادة_محاولة_إعادة_محاولة_بوليسي_شاولد_إعادة_محاولة": "asynclit.retry.RetryPolicy.should_retry",
    "اسينكليت_إعادة_محاولة_إعادة_محاولة_بوليسي_يكسيديد_منقضي": "asynclit.retry.RetryPolicy.exceeded_elapsed",
    "اسينكليت_تاسك_تاسك": "asynclit.task.Task",
    "اسينكليت_تاسك_تاسك_ستاتوس": "asynclit.task.TaskStatus",
    "اسينكليت_تاسك_تاسك_كانسيل": "asynclit.task.Task.cancel",
    "اسينكليت_تاسك_جديد_تاسك_يد": "asynclit.task.new_task_id",
    "اسينكليت_ستشيدولير_بدء_ستشيدولير": "asynclit.scheduler.start_scheduler",
    "اسينكليت_ستشيدولير_جلب_افتراضي_ستشيدولير": "asynclit.scheduler.get_default_scheduler",
    "اسينكليت_ستشيدولير_ستشيدول_كرون": "asynclit.scheduler.schedule_cron",
    "اسينكليت_ستشيدولير_ستشيدول_ينتيرفال": "asynclit.scheduler.schedule_interval",
    "اسينكليت_ستشيدولير_ستشيدوليد_تاسك": "asynclit.scheduler.ScheduledTask",
    "اسينكليت_ستشيدولير_ستشيدولير_ونافيلابل": "asynclit.scheduler.SchedulerUnavailable",
    "اسينكليت_ستشيدولير_شوتدون_ستشيدولير": "asynclit.scheduler.shutdown_scheduler",
    "اسينكليت_سيسيون_سيسيون_تاسكس": "asynclit.session.session_tasks",
    "اسينكليت_ماناجير_تاسك_ماناجير": "asynclit.manager.TaskManager",
    "اسينكليت_ماناجير_تاسك_ماناجير_جلب": "asynclit.manager.TaskManager.get",
    "اسينكليت_ماناجير_تاسك_ماناجير_ريجيستير_جلوبال": "asynclit.manager.TaskManager.register_global",
    "اسينكليت_ماناجير_تاسك_ماناجير_سوبميت": "asynclit.manager.TaskManager.submit",
    "اسينكليت_ماناجير_تاسك_ماناجير_كلينوب": "asynclit.manager.TaskManager.cleanup",
    "اسينكليت_ماناجير_جلب_افتراضي_ماناجير": "asynclit.manager.get_default_manager",
    "اسينكليت_ماناجير_شغّل": "asynclit.manager.run",
    "اسينكليت_وركير_جلب_وركير_لوب": "asynclit.worker.get_worker_loop",
    "اسينكليت_وركير_سوبميت_كورو": "asynclit.worker.submit_coro",
    "اسينكليت_وركير_شوتدون_وركير": "asynclit.worker.shutdown_worker",
}

ASYNCLIT_CONSTS = {
    "اسينكليت_ستشيدولير_TYPE_تشيكينج": "asynclit.scheduler.TYPE_CHECKING",
}

IMPORT_MODULES = ['asynclit', 'asynclit.manager', 'asynclit.retry', 'asynclit.scheduler', 'asynclit.session', 'asynclit.task', 'asynclit.worker']
IMPORT_CHECK = r"(?<![\w.])(?:asynclit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNCLIT_HELP = [
    "# asynclit - مكتبة asynclit للغة APL",
]

_ASYNCLIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asynclit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNCLIT_CONSTS:
        return ASYNCLIT_CONSTS[word]
    if word in ASYNCLIT_FUNCS:
        return ASYNCLIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNCLIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNCLIT_TOKEN.sub(_asynclit_replace, text)
