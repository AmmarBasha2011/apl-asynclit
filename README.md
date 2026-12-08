# مكتبة asynclit للغة APL

مكتبة asynclit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `asynclit`.

## التثبيت

```
عمار مكتبة تحميل asynclit
```

أو من داخل مشروعك:

```apl
استورد asynclit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `asynclit`، فلازم تكون متسطبة:

```
pip install asynclit
```

## الكلمات اللي بتضيفها

**28 عنصراً عربياً** (الدوال: 27، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسينكليت_إعادة_محاولة_إعادة_محاولة_بوليسي` | `asynclit.retry.RetryPolicy` | دالة |
| `اسينكليت_إعادة_محاولة_إعادة_محاولة_بوليسي_بدء_وقت` | `asynclit.retry.RetryPolicy.start_time` | دالة |
| `اسينكليت_إعادة_محاولة_إعادة_محاولة_بوليسي_تأخير_فور_محاولة` | `asynclit.retry.RetryPolicy.delay_for_attempt` | دالة |
| `اسينكليت_إعادة_محاولة_إعادة_محاولة_بوليسي_شاولد_إعادة_محاولة` | `asynclit.retry.RetryPolicy.should_retry` | دالة |
| `اسينكليت_إعادة_محاولة_إعادة_محاولة_بوليسي_يكسيديد_منقضي` | `asynclit.retry.RetryPolicy.exceeded_elapsed` | دالة |
| `اسينكليت_تاسك_تاسك` | `asynclit.task.Task` | دالة |
| `اسينكليت_تاسك_تاسك_ستاتوس` | `asynclit.task.TaskStatus` | دالة |
| `اسينكليت_تاسك_تاسك_كانسيل` | `asynclit.task.Task.cancel` | دالة |
| `اسينكليت_تاسك_جديد_تاسك_يد` | `asynclit.task.new_task_id` | دالة |
| `اسينكليت_ستشيدولير_بدء_ستشيدولير` | `asynclit.scheduler.start_scheduler` | دالة |
| `اسينكليت_ستشيدولير_جلب_افتراضي_ستشيدولير` | `asynclit.scheduler.get_default_scheduler` | دالة |
| `اسينكليت_ستشيدولير_ستشيدول_كرون` | `asynclit.scheduler.schedule_cron` | دالة |
| `اسينكليت_ستشيدولير_ستشيدول_ينتيرفال` | `asynclit.scheduler.schedule_interval` | دالة |
| `اسينكليت_ستشيدولير_ستشيدوليد_تاسك` | `asynclit.scheduler.ScheduledTask` | دالة |
| `اسينكليت_ستشيدولير_ستشيدولير_ونافيلابل` | `asynclit.scheduler.SchedulerUnavailable` | دالة |
| `اسينكليت_ستشيدولير_شوتدون_ستشيدولير` | `asynclit.scheduler.shutdown_scheduler` | دالة |
| `اسينكليت_سيسيون_سيسيون_تاسكس` | `asynclit.session.session_tasks` | دالة |
| `اسينكليت_ماناجير_تاسك_ماناجير` | `asynclit.manager.TaskManager` | دالة |
| `اسينكليت_ماناجير_تاسك_ماناجير_جلب` | `asynclit.manager.TaskManager.get` | دالة |
| `اسينكليت_ماناجير_تاسك_ماناجير_ريجيستير_جلوبال` | `asynclit.manager.TaskManager.register_global` | دالة |
| `اسينكليت_ماناجير_تاسك_ماناجير_سوبميت` | `asynclit.manager.TaskManager.submit` | دالة |
| `اسينكليت_ماناجير_تاسك_ماناجير_كلينوب` | `asynclit.manager.TaskManager.cleanup` | دالة |
| `اسينكليت_ماناجير_جلب_افتراضي_ماناجير` | `asynclit.manager.get_default_manager` | دالة |
| `اسينكليت_ماناجير_شغّل` | `asynclit.manager.run` | دالة |
| `اسينكليت_وركير_جلب_وركير_لوب` | `asynclit.worker.get_worker_loop` | دالة |
| `اسينكليت_وركير_سوبميت_كورو` | `asynclit.worker.submit_coro` | دالة |
| `اسينكليت_وركير_شوتدون_وركير` | `asynclit.worker.shutdown_worker` | دالة |
| `اسينكليت_ستشيدولير_TYPE_تشيكينج` | `asynclit.scheduler.TYPE_CHECKING` | ثابت |
