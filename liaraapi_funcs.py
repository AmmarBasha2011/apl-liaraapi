"""مولّد تلقائياً — مكتبة liaraapi لـ APL.

مكتبة liara للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية liara، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIARAAPI_FUNCS = {
    "ليارا_ليارا_اتر_قاموس": "liara.liara.AttrDict",
    "ليارا_ليارا_ليارا_API": "liara.liara.LiaraAPI",
    "ليارا_ليارا_ليارا_API_أغلق": "liara.liara.LiaraAPI.close",
    "ليارا_ليارا_ليارا_API_إنشاء_اب": "liara.liara.LiaraAPI.create_app",
    "ليارا_ليارا_ليارا_API_إنشاء_دومين": "liara.liara.LiaraAPI.create_domain",
    "ليارا_ليارا_ليارا_API_إنشاء_ديسك": "liara.liara.LiaraAPI.create_disk",
    "ليارا_ليارا_ليارا_API_إنشاء_ديسك_باكوب": "liara.liara.LiaraAPI.create_disk_backup",
    "ليارا_ليارا_ليارا_API_إنشاء_فتب": "liara.liara.LiaraAPI.create_ftp",
    "ليارا_ليارا_ليارا_API_احذف_اب": "liara.liara.LiaraAPI.delete_app",
    "ليارا_ليارا_ليارا_API_احذف_دومين": "liara.liara.LiaraAPI.delete_domain",
    "ليارا_ليارا_ليارا_API_احذف_ديسك": "liara.liara.LiaraAPI.delete_disk",
    "ليارا_ليارا_ليارا_API_احذف_فتب": "liara.liara.LiaraAPI.delete_ftp",
    "ليارا_ليارا_ليارا_API_تشيك_دومين": "liara.liara.LiaraAPI.check_domain",
    "ليارا_ليارا_ليارا_API_جلب_بروجيكت": "liara.liara.LiaraAPI.get_project",
    "ليارا_ليارا_ليارا_API_جلب_سوماري_ريبورت": "liara.liara.LiaraAPI.get_summary_report",
    "ليارا_ليارا_ليارا_API_جلب_كبو_ريبورت": "liara.liara.LiaraAPI.get_cpu_report",
    "ليارا_ليارا_ليارا_API_جلب_كورينت_ريليس": "liara.liara.LiaraAPI.get_current_release",
    "ليارا_ليارا_ليارا_API_جلب_لوجس": "liara.liara.LiaraAPI.get_logs",
    "ليارا_ليارا_ليارا_API_جلب_ميموري_ريبورت": "liara.liara.LiaraAPI.get_memory_report",
    "ليارا_ليارا_ليارا_API_جلب_نيتورك_ترانسميت_ريبورت": "liara.liara.LiaraAPI.get_network_transmit_report",
    "ليارا_ليارا_ليارا_API_جلب_نيتورك_ريسيف_ريبورت": "liara.liara.LiaraAPI.get_network_receive_report",
    "ليارا_ليارا_ليارا_API_حدّث_ينفس": "liara.liara.LiaraAPI.update_envs",
    "ليارا_ليارا_ليارا_API_دونلود_ديسك_باكوب": "liara.liara.LiaraAPI.download_disk_backup",
    "ليارا_ليارا_ليارا_API_ديسابل_سل": "liara.liara.LiaraAPI.disable_ssl",
    "ليارا_ليارا_ليارا_API_ريسيز_ديسك": "liara.liara.LiaraAPI.resize_disk",
    "ليارا_ليارا_ليارا_API_ضبط_دومين_بروجيكت": "liara.liara.LiaraAPI.set_domain_project",
    "ليارا_ليارا_ليارا_API_ضبط_دومين_ريديريكت": "liara.liara.LiaraAPI.set_domain_redirect",
    "ليارا_ليارا_ليارا_API_قائمة_ابليتس": "liara.liara.LiaraAPI.list_applets",
    "ليارا_ليارا_ليارا_API_قائمة_بروجيكتس": "liara.liara.LiaraAPI.list_projects",
    "ليارا_ليارا_ليارا_API_قائمة_دومينس": "liara.liara.LiaraAPI.list_domains",
    "ليارا_ليارا_ليارا_API_قائمة_ديسك_باكوبس": "liara.liara.LiaraAPI.list_disk_backups",
    "ليارا_ليارا_ليارا_API_قائمة_ديسكس": "liara.liara.LiaraAPI.list_disks",
    "ليارا_ليارا_ليارا_API_قائمة_ريليسيس": "liara.liara.LiaraAPI.list_releases",
    "ليارا_ليارا_ليارا_API_قائمة_فتبس": "liara.liara.LiaraAPI.list_ftps",
    "ليارا_ليارا_ليارا_API_ينابل_سل": "liara.liara.LiaraAPI.enable_ssl",
}

LIARAAPI_CONSTS = {
}

IMPORT_MODULES = ['liara', 'liara.liara']
IMPORT_CHECK = r"(?<![\w.])(?:liara)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIARAAPI_HELP = [
    "# liaraapi - مكتبة liara للغة APL",
]

_LIARAAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _liaraapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIARAAPI_CONSTS:
        return LIARAAPI_CONSTS[word]
    if word in LIARAAPI_FUNCS:
        return LIARAAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIARAAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIARAAPI_TOKEN.sub(_liaraapi_replace, text)
