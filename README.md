Last updated: 2026-12-08

# مكتبة liaraapi للغة APL

مكتبة liara للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `liara`.

## التثبيت

```
عمار مكتبة تحميل liaraapi
```

أو من داخل مشروعك:

```apl
استورد liara
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `liara`، فلازم تكون متسطبة:

```
pip install LiaraAPI
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 35، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليارا_ليارا_اتر_قاموس` | `liara.liara.AttrDict` | دالة |
| `ليارا_ليارا_ليارا_API` | `liara.liara.LiaraAPI` | دالة |
| `ليارا_ليارا_ليارا_API_أغلق` | `liara.liara.LiaraAPI.close` | دالة |
| `ليارا_ليارا_ليارا_API_إنشاء_اب` | `liara.liara.LiaraAPI.create_app` | دالة |
| `ليارا_ليارا_ليارا_API_إنشاء_دومين` | `liara.liara.LiaraAPI.create_domain` | دالة |
| `ليارا_ليارا_ليارا_API_إنشاء_ديسك` | `liara.liara.LiaraAPI.create_disk` | دالة |
| `ليارا_ليارا_ليارا_API_إنشاء_ديسك_باكوب` | `liara.liara.LiaraAPI.create_disk_backup` | دالة |
| `ليارا_ليارا_ليارا_API_إنشاء_فتب` | `liara.liara.LiaraAPI.create_ftp` | دالة |
| `ليارا_ليارا_ليارا_API_احذف_اب` | `liara.liara.LiaraAPI.delete_app` | دالة |
| `ليارا_ليارا_ليارا_API_احذف_دومين` | `liara.liara.LiaraAPI.delete_domain` | دالة |
| `ليارا_ليارا_ليارا_API_احذف_ديسك` | `liara.liara.LiaraAPI.delete_disk` | دالة |
| `ليارا_ليارا_ليارا_API_احذف_فتب` | `liara.liara.LiaraAPI.delete_ftp` | دالة |
| `ليارا_ليارا_ليارا_API_تشيك_دومين` | `liara.liara.LiaraAPI.check_domain` | دالة |
| `ليارا_ليارا_ليارا_API_جلب_بروجيكت` | `liara.liara.LiaraAPI.get_project` | دالة |
| `ليارا_ليارا_ليارا_API_جلب_سوماري_ريبورت` | `liara.liara.LiaraAPI.get_summary_report` | دالة |
| `ليارا_ليارا_ليارا_API_جلب_كبو_ريبورت` | `liara.liara.LiaraAPI.get_cpu_report` | دالة |
| `ليارا_ليارا_ليارا_API_جلب_كورينت_ريليس` | `liara.liara.LiaraAPI.get_current_release` | دالة |
| `ليارا_ليارا_ليارا_API_جلب_لوجس` | `liara.liara.LiaraAPI.get_logs` | دالة |
| `ليارا_ليارا_ليارا_API_جلب_ميموري_ريبورت` | `liara.liara.LiaraAPI.get_memory_report` | دالة |
| `ليارا_ليارا_ليارا_API_جلب_نيتورك_ترانسميت_ريبورت` | `liara.liara.LiaraAPI.get_network_transmit_report` | دالة |
| `ليارا_ليارا_ليارا_API_جلب_نيتورك_ريسيف_ريبورت` | `liara.liara.LiaraAPI.get_network_receive_report` | دالة |
| `ليارا_ليارا_ليارا_API_حدّث_ينفس` | `liara.liara.LiaraAPI.update_envs` | دالة |
| `ليارا_ليارا_ليارا_API_دونلود_ديسك_باكوب` | `liara.liara.LiaraAPI.download_disk_backup` | دالة |
| `ليارا_ليارا_ليارا_API_ديسابل_سل` | `liara.liara.LiaraAPI.disable_ssl` | دالة |
| `ليارا_ليارا_ليارا_API_ريسيز_ديسك` | `liara.liara.LiaraAPI.resize_disk` | دالة |
| `ليارا_ليارا_ليارا_API_ضبط_دومين_بروجيكت` | `liara.liara.LiaraAPI.set_domain_project` | دالة |
| `ليارا_ليارا_ليارا_API_ضبط_دومين_ريديريكت` | `liara.liara.LiaraAPI.set_domain_redirect` | دالة |
| `ليارا_ليارا_ليارا_API_قائمة_ابليتس` | `liara.liara.LiaraAPI.list_applets` | دالة |
| `ليارا_ليارا_ليارا_API_قائمة_بروجيكتس` | `liara.liara.LiaraAPI.list_projects` | دالة |
| `ليارا_ليارا_ليارا_API_قائمة_دومينس` | `liara.liara.LiaraAPI.list_domains` | دالة |
| `ليارا_ليارا_ليارا_API_قائمة_ديسك_باكوبس` | `liara.liara.LiaraAPI.list_disk_backups` | دالة |
| `ليارا_ليارا_ليارا_API_قائمة_ديسكس` | `liara.liara.LiaraAPI.list_disks` | دالة |
| `ليارا_ليارا_ليارا_API_قائمة_ريليسيس` | `liara.liara.LiaraAPI.list_releases` | دالة |
| `ليارا_ليارا_ليارا_API_قائمة_فتبس` | `liara.liara.LiaraAPI.list_ftps` | دالة |
| `ليارا_ليارا_ليارا_API_ينابل_سل` | `liara.liara.LiaraAPI.enable_ssl` | دالة |
